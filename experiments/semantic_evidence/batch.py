"""Compare the existing answer-file runner with llmbatch from a reviewed checkout."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import time
from pathlib import Path

from benchmark import peak_rss_kib
from rengine.llm_cli import CLIError, run_files


class Handler:
    def __init__(self):
        self.calls = []
        self.failure = None

    def complete(self, prompt):
        self.calls.append(prompt)
        if prompt == self.failure:
            raise CLIError("injected failure")
        if prompt == "malformed":
            return "{"
        return json.dumps({"value": prompt, "claims": [] if prompt == "empty" else [prompt]})


def import_answer(text):
    item = json.loads(text)
    return {"sources": 1, "value": item["value"], "claims": item["claims"]}


def run_baseline(root, handler, items):
    paths = []
    for identity, payload in items:
        path = root / f"{identity}.md"
        if not path.exists() or path.read_text(encoding="utf-8") != payload:
            path.write_text(payload, encoding="utf-8")
        paths.append(path)
    return run_files(handler, paths, import_answer, retries=0, log=lambda _: None)


def elapsed(call):
    wall, cpu = time.perf_counter(), time.process_time()
    result = call()
    return result, {"wall_seconds": time.perf_counter()-wall,
                    "cpu_seconds": time.process_time()-cpu}


def disk_bytes(root):
    return sum(path.stat().st_size for path in root.glob("*") if path.is_file())


def baseline(root, count):
    handler = Handler()
    workload = [(str(i), f"payload {i}") for i in range(count)]
    rows, fresh = elapsed(lambda: run_baseline(root, handler, workload))
    if len(rows) != count or any('failed' in row for row in rows):
        raise RuntimeError('fresh run did not account for every item')
    fresh.update(calls=len(handler.calls), bytes=disk_bytes(root))
    handler.calls.clear()
    rows, resume = elapsed(lambda: run_baseline(root, handler, workload))
    resume.update(calls=len(handler.calls), recovered=len(rows))
    partial_root = root / "partial"
    partial_root.mkdir()
    run_baseline(partial_root, handler, workload[:1])
    handler.calls.clear()
    run_baseline(partial_root, handler, workload[:3])
    partial_calls = len(handler.calls)
    old = run_baseline(root, handler, [("0", "new prompt")])[0]["value"]
    handler.failure = "failure"
    failed = run_baseline(root, handler, [("bad", "failure")])[0]
    handler.failure = None
    recovered = run_baseline(root, handler, [("bad", "failure")])[0]
    empty = run_baseline(root, handler, [("empty", "empty")])[0]
    try:
        run_baseline(root, handler, [("malformed", "malformed")])
    except json.JSONDecodeError:
        malformed = "raises JSONDecodeError"
    else:
        malformed = "returned"
    (root / "1.answer.md").write_text('{"value":', encoding="utf-8")
    try:
        run_baseline(root, handler, workload[:3])
    except json.JSONDecodeError:
        torn = "raises JSONDecodeError"
    else:
        torn = "returned"
    return {"fresh": fresh, "resume": resume, "changed_prompt_same_id_reused": old != "new prompt",
            "calls_on_clean_partial_resume": partial_calls,
            "failed_then_retried": "failed" in failed and recovered["value"] == "failure",
            "empty_retained": empty["claims"] == [], "malformed": malformed, "torn": torn}


def batch(root, count):
    from llmbatch import BatchConfig, BatchProcessor, Item

    handler = Handler()
    config = BatchConfig(concurrency=1, max_attempts=1)
    checkpoint = root / "state.jsonl"

    def runner(path=checkpoint):
        return BatchProcessor(lambda prompt: import_answer(handler.complete(prompt)),
                              path, config)

    workload = [Item(str(i), f"payload {i}") for i in range(count)]
    fresh_result, fresh = elapsed(lambda: runner().run(workload))
    if fresh_result.ok != count:
        raise RuntimeError("fresh run did not account for every item")
    fresh.update(calls=len(handler.calls), bytes=disk_bytes(root))
    handler.calls.clear()
    result, resume = elapsed(lambda: runner().run(workload))
    processor = runner()
    resume.update(calls=len(handler.calls), recovered=result.skipped)
    previous_calls = len(handler.calls)
    processor.run([Item("0", "new prompt")])
    stale = len(handler.calls) == previous_calls
    versioned_id = "0:" + hashlib.sha256(b"new prompt:v2").hexdigest()
    versioned = processor.run([Item(versioned_id, "new prompt")]).ok == 1

    fault = runner(root / "faults.jsonl")
    items = [Item("bad", "failure"), Item("empty", "empty"), Item("json", "malformed")]
    handler.failure = "failure"
    stats = fault.run(items)
    handler.failure = None
    retried = fault.retry_failures(items)

    partial_path = root / "partial.jsonl"
    runner(partial_path).run(workload[:1])
    handler.calls.clear()
    runner(partial_path).run(workload[:3])
    partial_calls = len(handler.calls)
    duplicate = runner(root / "duplicate.jsonl").run([Item("same", "x"), Item("same", "y")])

    torn_path = root / "torn.jsonl"
    runner(torn_path).run(workload[:1])
    with torn_path.open("ab") as stream:
        stream.write(b'{"id":')
    restarted = runner(torn_path)
    after = restarted.run(workload[:3])
    reread = runner(torn_path)
    visible = len(reread.checkpoint)
    replayed = reread.run(workload[:3])
    return {"fresh": fresh, "resume": resume, "changed_prompt_same_id_reused": stale,
            "changed_versioned_id_processed": versioned,
            "calls_on_clean_partial_resume": partial_calls,
            "duplicate_input_id_successes": duplicate.ok,
            "injected_failed": stats.failed, "initial_success": stats.ok,
            "retry_success": retried.ok, "retry_failed": retried.failed,
            "retry_skipped": retried.skipped,
            "torn_resume_success": after.ok, "torn_visible_after_reopen": visible,
            "torn_duplicate_calls_on_second_restart": replayed.ok}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--llmbatch-source", type=Path)
    parser.add_argument("--count", type=int, default=8398)
    parser.add_argument("--arm", choices=("baseline", "llmbatch"), required=True)
    args = parser.parse_args()
    if args.count < 3:
        parser.error("--count must be at least 3")
    if args.arm == "llmbatch":
        if not args.llmbatch_source:
            parser.error("--llmbatch-source must point to the source directory of the pinned checkout")
        sys.path.insert(0, str(args.llmbatch_source.resolve()))
    run = baseline if args.arm == "baseline" else batch
    with tempfile.TemporaryDirectory(prefix="semantic-evidence-") as work:
        result = run(Path(work), args.count)
    result.update(peak_rss_kib=peak_rss_kib(), arm=args.arm, count=args.count, python=sys.version.split()[0])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
