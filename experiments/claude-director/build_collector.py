"""Build the installable page and the extension's copy from collector.js:
python build_collector.py [destination.html]"""
import html
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = """<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>Research Collector v4</title>
<style>body{{font:16px system-ui;max-width:760px;margin:60px auto;padding:0 22px}}a.install{{display:inline-block;background:#174d80;color:#fff;padding:14px 20px;text-decoration:none;border-radius:8px}}textarea{{width:100%;height:100px;font:12px monospace}}</style></head><body>
<h1>Research Collector v4</h1>
<p>Google (web, Books), Scholar, GitHub, Google Patents, IEEE Xplore, ACM DL, SSRN, ResearchGate, YouTube, X.
Citește doar linkurile deja afișate pe pagină. Nu trece singur la pagina următoare.</p>
<p>Afișează bara de bookmarkuri (Ctrl + Shift + B), apoi trage butonul pe bară. Înlocuiește v3; lista salvată rămâne.</p>
<p><a class="install" href="{url}">Colectează rezultatele v4</a></p>
<p>Dacă tragerea nu merge, creează un bookmark și pune tot textul de mai jos la adresă.</p>
<textarea readonly onclick="this.select()">{url}</textarea></body></html>
"""


def build() -> str:
    source = (HERE / "collector.js").read_text(encoding="utf-8")
    url = "javascript:" + urllib.parse.quote(source, safe="")
    return PAGE.format(url=html.escape(url))


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "firefox-research-collector-v4.html"
    target.write_text(build(), encoding="utf-8")
    (HERE / "firefox-extension" / "collect.js").write_bytes((HERE / "collector.js").read_bytes())
    print(target, target.stat().st_size)
