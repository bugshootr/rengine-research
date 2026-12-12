"""Evaluare LLM automata prin CLI-urile locale ale abonamentelor tale: Codex (ChatGPT) sau
Claude Code (Claude). Fara API-uri platite si fara chei: fiecare CLI foloseste contul cu care
esti deja autentificat in el. Loturile si raspunsurile se scriu pe disc exact ca la fluxul
manual (review_01.md -> review_01.answer.md), deci totul ramane trasabil si reluabil."""
from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

PROVIDERS = ("codex", "claude")


def _version_key(path: str):
    return [int(x) if x.isdigit() else x for x in re.split(r"[\\/._-]", path)]


def find_cli(name: str, cfg: dict) -> str | None:
    """Ordinea: calea din profil ([llm] codex_cmd / claude_cmd), PATH, apoi copia inclusa in
    aplicatia desktop (cea mai noua versiune; calea se schimba la actualizari)."""
    lc = cfg.get("llm", {})
    explicit = lc.get(f"{name}_cmd")
    if explicit and Path(explicit).exists():
        return explicit
    found = shutil.which(name)
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA", "")
    patterns = {
        "codex": [os.path.join(local, "OpenAI", "Codex", "bin", "*", "codex.exe")],
        "claude": [os.path.join(local, "Claude-Data", "*", "claude-code", "*", "*", "claude.exe"),
                   os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")],
    }[name]
    hits = [h for p in patterns for h in glob.glob(p)]
    if not hits:
        return None
    if name == "codex":   # folderele sunt hash-uri: cel mai recent modificat
        return max(hits, key=os.path.getmtime)
    return max(hits, key=_version_key)


# Evaluatorul primeste text de pe web (neincrezut): nu are voie sa aiba unelte. Fara shell,
# cautare web, MCP, plugin-uri sau skill-uri -- altfel poate citi fisiere, cauta informatii
# in afara sursei (evaluare contaminata) sau scoate date din calculator.
CODEX_DISABLE = ("shell_tool", "unified_exec", "plugins", "apps", "skill_search", "multi_agent",
                 "image_generation", "computer_use", "browser_use", "browser_use_external",
                 "browser_use_full_cdp_access", "in_app_browser", "goals", "tool_suggest",
                 "view_image", "hooks", "code_mode_host", "sleep_tool")
TOOL_ITEMS = {"command_execution", "web_search", "mcp_tool_call", "file_change"}


def _clean_env() -> dict:
    """Procesul copil nu mosteneste variabilele unei sesiuni Claude Code gazda."""
    return {k: v for k, v in os.environ.items()
            if not (k == "CLAUDECODE" or k.startswith("CLAUDE_CODE_")
                    or k.startswith("CLAUDE_AGENT_SDK") or k == "CLAUDE_PID")}


class CLIError(RuntimeError):
    pass


class CLIProvider:
    def __init__(self, name: str, cfg: dict, model: str | None = None, timeout: int = 1200):
        if name not in PROVIDERS:
            raise ValueError(f"--via trebuie sa fie unul din {PROVIDERS}")
        self.name = name
        self.exe = find_cli(name, cfg)
        if not self.exe:
            raise CLIError(f"nu gasesc CLI-ul {name}; seteaza [llm] {name}_cmd in profil")
        self.model = model or cfg.get("llm", {}).get(f"{name}_model") or None
        self.timeout = timeout
        self.effort = cfg.get("llm", {}).get(f"{name}_effort") or None
        self.usage = {"calls": 0, "input_tokens": 0, "cached_input_tokens": 0,
                      "output_tokens": 0, "seconds": 0.0}

    # --- un apel -------------------------------------------------------------------------
    def complete(self, prompt: str) -> str:
        t0 = time.time()
        with tempfile.TemporaryDirectory(prefix="rengine_llm_") as work:
            text, usage = (self._codex if self.name == "codex" else self._claude)(prompt, work)
        self.usage["calls"] += 1
        self.usage["seconds"] += time.time() - t0
        for k in ("input_tokens", "cached_input_tokens", "output_tokens"):
            self.usage[k] += int(usage.get(k) or 0)
        return text

    def _run(self, cmd: list[str], prompt: str, cwd: str) -> subprocess.CompletedProcess:
        try:
            return subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", cwd=cwd,
                                  env=_clean_env(), timeout=self.timeout)
        except subprocess.TimeoutExpired as e:
            raise CLIError(f"{self.name}: fara raspuns in {self.timeout}s") from e

    def _codex(self, prompt: str, work: str):
        # Folder gol + sandbox read-only: modelul nu are ce citi sau modifica pe disc.
        out = os.path.join(work, "answer.txt")
        cmd = [self.exe, "exec", "--sandbox", "read-only", "--skip-git-repo-check",
               "--ephemeral", "--color", "never", "-C", work, "-o", out, "--json",
               "--ignore-user-config", "--ignore-rules", "-c", 'web_search="disabled"']
        for feature in CODEX_DISABLE:
            cmd += ["--disable", feature]
        if self.model:
            cmd += ["-m", self.model]
        if self.effort:                 # low = mult mai rapid pentru sarcini de clasificare
            cmd += ["-c", f'model_reasoning_effort="{self.effort}"']
        p = self._run(cmd + ["-"], prompt, work)
        usage = {}
        for line in p.stdout.splitlines():
            if '"turn.completed"' in line:
                try:
                    usage = json.loads(line).get("usage", {})
                except ValueError:
                    pass
        used = set()
        for line in p.stdout.splitlines():
            try:
                kind = (json.loads(line).get("item") or {}).get("type")
            except (ValueError, AttributeError):
                continue
            if kind in TOOL_ITEMS:
                used.add(kind)
        if used:            # izolarea a esuat (ex. o versiune noua de Codex): raspunsul nu se foloseste
            raise CLIError(f"codex a folosit unelte ({', '.join(sorted(used))}); raspuns respins")
        if p.returncode != 0 or not os.path.exists(out):
            raise CLIError(f"codex a esuat (cod {p.returncode}): {p.stderr.strip()[-400:]}")
        return Path(out).read_text(encoding="utf-8", errors="replace"), usage

    def _claude(self, prompt: str, work: str):
        # Fara unelte: doar text in, text out.
        cmd = [self.exe, "-p", "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
               "--no-session-persistence",
               "--output-format", "json"]
        if self.model:
            cmd += ["--model", self.model]
        p = self._run(cmd, prompt, work)
        try:
            j = json.loads(p.stdout)
        except ValueError as e:
            raise CLIError(f"claude: raspuns ne-JSON (cod {p.returncode}): "
                           f"{(p.stderr or p.stdout).strip()[-400:]}") from e
        if j.get("is_error"):
            msg = j.get("result") or j.get("terminal_reason") or "eroare"
            if "login" in str(msg).lower():
                msg += f"  -> autentifica-te o data: \"{self.exe}\" apoi /login"
            raise CLIError(f"claude: {msg}")
        u = j.get("usage", {})
        return j.get("result", ""), {
            "input_tokens": (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
            + (u.get("cache_creation_input_tokens") or 0),
            "cached_input_tokens": u.get("cache_read_input_tokens") or 0,
            "output_tokens": u.get("output_tokens") or 0}

    def check(self) -> str:
        """Test scurt: confirma ca CLI-ul raspunde si e autentificat."""
        return self.complete('Raspunde exact cu: {"ok": true}').strip()


def run_files(provider: CLIProvider, paths: list[Path], importer, retries: int = 1,
              log=print) -> list[dict]:
    """Trimite fiecare lot, salveaza raspunsul langa el, il importa. Un lot deja raspuns
    (exista .answer.md) e doar reimportat, deci o rulare intrerupta se poate relua."""
    results = []
    for p in paths:
        ans = p.with_name(p.stem + ".answer.md")
        if ans.exists() and ans.stat().st_size > 0:
            st = importer(ans.read_text(encoding="utf-8"))
            log(f"  {p.name}: deja raspuns, reimportat")
            results.append(st)
            continue
        prompt = p.read_text(encoding="utf-8")
        st, last_err = None, None
        for attempt in range(retries + 1):
            try:
                text = provider.complete(prompt)
            except CLIError as e:
                last_err = str(e)
                if "login" in last_err.lower():
                    raise
                continue
            st = importer(text)
            if st.get("sources", 0) or st.get("conclusions", 0) or attempt == retries:
                ans.write_text(text, encoding="utf-8")
                break
            last_err = f"niciun element valid importat ({len(st.get('errors', []))} erori)"
        if st is None:
            log(f"  {p.name}: ESUAT - {last_err}")
            results.append({"failed": p.name, "error": last_err})
            continue
        log(f"  {p.name}: {json.dumps({k: v for k, v in st.items() if k != 'errors'}, ensure_ascii=False)}")
        results.append(st)
    return results
