"""Producer for the R0 harness: one task prompt in, one markdown report out.

  python -m rengine.bench produce ... --cwd experimental --cmd
    "python -m rengine.bench.producer --prompt-file {prompt_file} --out-file {out_file}
     --task-id {task_id} --deadline {deadline_s}"

Steps: Claude turns the prompt into a search topic and subtopics, the engine collects, Claude screens,
reviews and synthesises (`llm-run`), and Claude writes the report from the quote-checked claims. Only the
prompt reaches this process, never a rubric. `--dry-run` uses no network and no tokens."""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

from ..director.untrusted import wrap

WRITER_RESERVE_TOKENS = 150_000     # left for the final report call
CALL_OVERHEAD = 15_000              # what the CLI adds to each prompt, rounded up
MAX_EVIDENCE_CHARS = 200_000


class OutOfBudget(BaseException):
    """BaseException, so no `except Exception` inside the engine swallows it."""


class Budget:
    def __init__(self, max_tokens: int, deadline_s: float, clock=time.monotonic):
        self.max_tokens, self.clock = max_tokens, clock
        self.end = clock() + deadline_s
        self.reserve_s = min(300.0, deadline_s * 0.2)
        self.calls: list[dict] = []
        self.writing = False

    def used(self) -> int:
        return sum(c["input"] + c["output"] for c in self.calls)

    def call(self, provider, prompt: str, complete) -> str:
        need = CALL_OVERHEAD + int(len(prompt) / 3.5 * 1.5)
        limit = self.max_tokens - (0 if self.writing else WRITER_RESERVE_TOKENS)
        left = self.end - self.clock() - (0 if self.writing else self.reserve_s)
        if self.used() + need > limit:
            raise OutOfBudget(f"tokens: used {self.used()}, next call about {need}, limit {limit}")
        if left < 30:
            raise OutOfBudget("time: the rest is kept for the report")
        provider.timeout = int(min(provider.timeout, left))
        before = dict(provider.usage)
        try:
            return complete(provider, prompt)
        finally:
            self.calls.append({"input": provider.usage["input_tokens"] - before["input_tokens"],
                               "output": provider.usage["output_tokens"] - before["output_tokens"]})


def plan(ask, prompt: str) -> tuple[str, list[str]]:
    answer = ask("Plan web and academic searches for the research task below. Answer with JSON only: "
                 '{"topic": "<search phrase, at most 12 words>", "subtopics": ["<up to 8 short search '
                 'phrases covering different parts of the task>"]}\n\nTASK:\n' + prompt)
    try:
        data = json.loads(re.search(r"\{.*\}", answer, re.S).group(0))
        topic = " ".join(str(data["topic"]).split())[:200]
        subs = [" ".join(str(s).split())[:120] for s in data.get("subtopics", []) if str(s).strip()][:8]
        if topic:
            return topic, subs
    except (AttributeError, KeyError, TypeError, ValueError):
        pass
    return " ".join(prompt.split())[:200], []


def evidence(store, run_id: int) -> tuple[str, list[str]]:
    """Text for the writer and the source URLs, numbered as cited."""
    claims = store.q("SELECT c.id, c.text, c.quote, s.url, s.title FROM claims c JOIN sources s "
                     "ON s.id=c.source_id WHERE c.run_id=? AND c.quote_verified=1 ORDER BY c.id", (run_id,))
    urls: list[str] = []
    number: dict[int, int] = {}
    lines: dict[int, str] = {}
    for c in claims:
        if c["url"] not in urls:
            urls.append(c["url"])
        n = number[c["id"]] = urls.index(c["url"]) + 1
        lines[c["id"]] = f"[{n}] {c['text']}\n    quote: \"{c['quote']}\" ({c['title'] or c['url']})"
    conclusions = []
    for row in store.q("SELECT id, text, confidence FROM conclusions WHERE run_id=? ORDER BY id", (run_id,)):
        refs = sorted({number[s["claim_id"]] for s in store.q(
            "SELECT claim_id FROM conclusion_support WHERE conclusion_id=?", (row["id"],))
            if s["claim_id"] in number})
        conclusions.append(f"- ({row['confidence']}) {row['text']} " + "".join(f"[{n}]" for n in refs))
    body = "\n".join(["CONCLUSIONS:", *conclusions, "", "QUOTE-CHECKED CLAIMS:", *lines.values()])
    return body[:MAX_EVIDENCE_CHARS], urls


def write_report(ask, prompt: str, store, run_id: int) -> str:
    body, urls = evidence(store, run_id)
    if not urls:
        raise RuntimeError("no quote-checked claims, so no report was written")
    report = ask(
        "Write the final research report that answers the task, in markdown, in the language of the task. "
        "Use only the evidence below. Cite it inline with its numbers, like [3]. Say plainly what the "
        "evidence does not cover. Do not add a reference list; it is appended for you. Output the report "
        "only.\n\nTASK:\n" + prompt + "\n\nEVIDENCE:\n" + wrap(body, "collected-evidence")).strip()
    cited = sorted({int(n) for n in re.findall(r"\[(\d+)\]", report) if 0 < int(n) <= len(urls)})
    return report + "\n\n## References\n\n" + "".join(f"[{n}] {urls[n - 1]}\n" for n in cited)


def engine_collect(work: Path, topic: str, subtopics: list[str], prompt: str, profile: str, minutes: int):
    from .. import cli
    args = ["--db", str(work / "run.db"), "--out", str(work / "out"), "deep", topic, "--objective", prompt,
            "--profile", profile, "--project", "r0", "--max-minutes", str(minutes), "--no-export"]
    for s in subtopics:
        args += ["--subtopic", s]
    cli.main(args)


def engine_review(work: Path, model: str):
    from .. import cli
    cli.main(["--db", str(work / "run.db"), "--out", str(work / "out"), "llm-run", "1", "--via", "claude",
              "--model", model])


def produce(prompt: str, work: Path, *, budget: Budget, profile: str = "default", model: str = "sonnet",
            provider=None, collect=engine_collect, review=engine_review) -> str:
    from ..config import load_profile
    from ..llm_cli import CLIProvider
    from ..store import Store
    work.mkdir(parents=True, exist_ok=True)
    provider = provider or CLIProvider("claude", load_profile(profile), model=model, timeout=600)
    cls = type(provider)
    complete = cls.complete
    cls.complete = lambda self, text: budget.call(self, text, complete)
    stopped = ""
    try:
        topic, subtopics = plan(provider.complete, prompt)
        minutes = max(1, int((budget.end - budget.clock()) * 0.45 / 60))
        collect(work, topic, subtopics, prompt, profile, minutes)
        try:
            review(work, model)
        except OutOfBudget as e:
            stopped = str(e)
        except SystemExit as e:             # llm-run exits on a CLI error; keep what was imported
            stopped = f"llm-run: {e}"
        budget.writing = True
        store = Store(work / "run.db")
        try:
            report = write_report(provider.complete, prompt, store, 1)
        finally:
            store.close()
    finally:
        cls.complete = complete
        (work / "usage.json").write_text(json.dumps(
            {"tokens": budget.used(), "calls": budget.calls, "review_stopped": stopped}, indent=1), "utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m rengine.bench.producer", description=__doc__.split("\n")[0])
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--out-file", required=True)
    ap.add_argument("--task-id", required=True)
    ap.add_argument("--deadline", type=float, required=True, help="seconds for the whole task")
    ap.add_argument("--max-tokens", type=int, default=1_000_000)
    ap.add_argument("--profile", default="default")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--work-dir", help="default: ~/.rengine-producer/<task>-<time>")
    ap.add_argument("--dry-run", action="store_true", help="no network, no tokens")
    a = ap.parse_args(argv)
    prompt = Path(a.prompt_file).read_text(encoding="utf-8-sig").strip()
    if a.dry_run:
        report = f"# DRY RUN {a.task_id}\n\nNo search and no model call was made.\n\n{prompt[:200]}\n"
    else:
        safe = re.sub(r"[^A-Za-z0-9_.-]", "_", a.task_id)[:60]
        work = Path(a.work_dir) if a.work_dir else \
            Path.home() / ".rengine-producer" / f"{safe}-{time.strftime('%Y%m%d-%H%M%S')}"
        report = produce(prompt, work, budget=Budget(a.max_tokens, a.deadline), profile=a.profile,
                         model=a.model)
        print(f"work: {work}")
    Path(a.out_file).write_text(report, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
