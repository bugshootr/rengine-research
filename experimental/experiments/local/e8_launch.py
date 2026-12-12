"""Runs an engine's research.py with the OpenAlex key attached, without changing engine files.

Usage: e8_launch.py <engine_dir> <research.py arguments...>
       e8_launch.py --check <engine_dir>

Before anything runs, it checks what an engine would otherwise skip or replace without failing.

The key is read from the .env named below, held in memory only and sent as a header to
api.openalex.org only, so it never enters URLs, databases, logs or the environment.
"""
import importlib.util
import os
import runpy
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

ENV_FILE = Path(os.environ.get("RENGINE_ENV_FILE",
                               r"C:\research-pipeline\research-pipeline\.env"))


MODULES = ("requests", "trafilatura", "truststore", "pypdf", "numpy", "model2vec", "yt_dlp")


def preflight(engine: Path) -> None:
    missing = [m for m in MODULES if importlib.util.find_spec(m) is None]
    if shutil.which("agent-reach") is None:
        missing.append("agent-reach (not on PATH)")
    if missing:
        sys.exit(f"E8 preflight failed for {engine}: missing {', '.join(missing)}")
    sys.path.insert(0, str(engine))
    from rengine import embed
    if not Path(embed.__file__).resolve().is_relative_to(engine):
        sys.exit(f"E8 preflight failed: rengine was imported from {embed.__file__}")
    try:
        embed.get_embedder("model2vec")   # "auto" would fall back to a lexical embedder
    except Exception as exc:
        sys.exit(f"E8 preflight failed for {engine}: embedding model: {exc}")


def load_key() -> str:
    for line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
        name, sep, value = line.partition("=")
        if sep and name.strip() == "OPENALEX_API_KEY":
            key = value.strip().strip("\"'")
            if key:
                return key
    sys.exit(f"OPENALEX_API_KEY is missing from {ENV_FILE}")


def attach_key(net_module, key: str) -> None:
    original = net_module.RequestsTransport.request

    def request(self, method, url, *, headers=None, **kw):
        parts = urlsplit(url)
        if parts.scheme == "https" and parts.hostname == "api.openalex.org":
            headers = {**(headers or {}), "Authorization": f"Bearer {key}"}
        return original(self, method, url, headers=headers, **kw)

    net_module.RequestsTransport.request = request


def main() -> None:
    check_only = sys.argv[1] == "--check"
    engine = Path(sys.argv[2 if check_only else 1]).resolve()
    preflight(engine)
    key = load_key()
    if check_only:
        print(f"ok: {engine}")
        return
    from rengine import net
    attach_key(net, key)
    sys.argv = [str(engine / "research.py"), *sys.argv[2:]]
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    main()
