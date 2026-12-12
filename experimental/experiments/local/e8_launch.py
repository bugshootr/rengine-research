"""Runs an engine's research.py with the OpenAlex key attached, without changing engine files.

Usage: e8_launch.py <engine_dir> <research.py arguments...>

The key is read from the .env named below, held in memory only and sent as a header to
api.openalex.org only, so it never enters URLs, databases, logs or the environment.
"""
import os
import runpy
import sys
from pathlib import Path
from urllib.parse import urlsplit

ENV_FILE = Path(os.environ.get("RENGINE_ENV_FILE",
                               r"C:\research-pipeline\research-pipeline\.env"))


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
    engine = Path(sys.argv[1]).resolve()
    sys.path.insert(0, str(engine))
    from rengine import net
    attach_key(net, load_key())
    sys.argv = [str(engine / "research.py"), *sys.argv[2:]]
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    main()
