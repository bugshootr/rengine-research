"""Componente simulate pentru teste: un mic web (HTML, PDF, robots.txt), SearXNG,
o sursa academica si un runner Agent Reach. Fara retea reala."""
from __future__ import annotations

import json
import random
import re
from urllib.parse import urlsplit

from rengine.net import Fetched
from rengine.sources.base import RawResult, SearchOutcome, Source

TOPIC = "home solar battery storage"

SUBTOPIC_TEXT = {
    "degradation": "battery degradation and capacity fade over years of daily cycling; lithium "
                   "iron phosphate cells keep about 80 percent capacity after 6000 cycles",
    "payback": "installation cost and payback period; a 10 kWh battery costs 7000 EUR installed "
               "and the payback period ranges from 8 to 14 years depending on tariffs",
    "inverter": "hybrid inverter efficiency and round trip losses; measured round trip "
                "efficiency is 88 to 92 percent with DC coupled systems",
    "netmetering": "net metering policy and grid export tariffs; when export tariffs drop, "
                   "self consumption with home batteries becomes more valuable",
}
INTENT_TEXT = {
    "experience": "I've been using my home solar battery for 2 years. In my experience the "
                  "capacity after 18 months is 94 percent and I measured 5.2 kWh per day.",
    "criticism": "The main problem is the high cost; another downside is limited warranty and "
                 "the risk of degradation. Critics say the payback is overrated.",
    "comparison": "Compared with a generator, the battery vs grid export comparison shows "
                  "alternatives such as heat pumps can be better than storage.",
    "evidence": "A 2025 study with 1,200 participants measured self consumption; the data "
                "show 31% higher savings (n = 1200, p < 0.05) according to the survey [1] [2].",
    "recommendation": "I recommend sizing the battery to your evening load; you should go with "
                      "LFP chemistry. It is worth it if export tariffs are low.",
}


VOCAB = """neighbour garden ladder weekend contractor permit electrician scaffolding invoice
receipt bank loan mortgage interest subsidy grant municipality council regulation inspection
certificate firmware update app dashboard notification wifi router cable conduit breaker fuse
garage basement attic insulation window chimney gutter snow storm hail lightning surge outage
blackout generator fuel diesel camping caravan boat cabin farm barn tractor irrigation pump well
water heater shower kettle oven fridge freezer dishwasher laundry dryer vacuum television console
computer server office school hospital pharmacy bakery restaurant hotel tourism airport train bus
bicycle scooter motorbike truck delivery warehouse factory steel copper aluminium glass plastic
recycling landfill compost forest river lake mountain valley coast island desert climate weather
forecast morning afternoon night holiday family children parents grandparents friends colleagues
manager budget spreadsheet calendar meeting deadline project contract lawyer insurance claim
broker agent customer support ticket complaint refund shipping warranty registration""".split()


def pdf_bytes(text: str) -> bytes:
    """PDF minimal valid cu un singur rand de text."""
    stream = f"BT /F1 11 Tf 40 760 Td ({text}) Tj ET".encode("latin-1")
    objs = [b"<</Type/Catalog/Pages 2 0 R>>", b"<</Type/Pages/Kids[3 0 R]/Count 1>>",
            b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents 4 0 R"
            b"/Resources<</Font<</F1 5 0 R>>>>>>",
            b"<</Length " + str(len(stream)).encode() + b">>stream\n" + stream + b"\nendstream",
            b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
    out = b"%PDF-1.4\n"
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += f"{i} 0 obj".encode() + o + b"endobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{o:010d} 00000 n \n".encode() for o in offs)
    out += f"trailer<</Size {len(objs) + 1}/Root 1 0 R>>\nstartxref\n{xref}\n%%EOF".encode()
    return out


def build_corpus(n: int = 80, seed: int = 7) -> dict[str, dict]:
    rnd = random.Random(seed)
    subs, intents = list(SUBTOPIC_TEXT), list(INTENT_TEXT)
    pages = {}
    for i in range(n):
        dom = f"site{i % 23}.test"
        sub = subs[i % len(subs)]
        intent = intents[(i // 3) % len(intents)]
        paras = [f"Home solar battery storage: {SUBTOPIC_TEXT[sub]}.", INTENT_TEXT[intent]]
        # text propriu, ca paginile sa nu fie duplicate intre ele
        # text propriu, variat (cuvinte reale din domenii diferite), ca paginile sa nu fie
        # duplicate intre ele nici semantic
        sents = []
        for _ in range(12):
            sents.append(" ".join(rnd.sample(VOCAB, 11)).capitalize() + ".")
        paras.append(f"Notes {i}: " + " ".join(sents))
        paras.append(f"Detail {i}: measured value {rnd.randint(10, 99)}.{rnd.randint(0, 9)} "
                     f"percent at {rnd.randint(1, 9)} kW with {rnd.randint(2, 20)} kWh capacity.")
        pages[f"http://{dom}/article/{i}"] = {"title": f"Solar battery {sub} {intent} #{i}",
                                              "paras": paras, "sub": sub, "intent": intent,
                                              "date": f"2025-{(i % 12) + 1:02d}-10"}
    # duplicat exact al paginii 3, pe alt domeniu
    pages["http://copycat.test/stolen/3"] = {**pages["http://site3.test/article/3"],
                                             "date": "2025-11-30"}
    # pagina derivata: preia aproape tot textul paginii 4 si adauga putin
    p4 = pages["http://site4.test/article/4"]
    pages["http://aggregator.test/news/4"] = {**p4, "title": "Aggregated: " + p4["title"],
                                              "paras": p4["paras"] + ["Aggregator comment."],
                                              "date": "2025-12-01"}
    pages["http://thin.test/solar-battery"] = {"title": "Solar battery", "paras":
                                               ["Solar battery storage. Click here."],
                                               "sub": "payback", "intent": "", "date": ""}
    pages["http://cooking.test/pasta"] = {"title": "Best pasta recipe", "paras": [
        "Boil water, add salt, cook spaghetti for nine minutes, serve with tomato sauce and "
        "basil. Italian grandmothers recommend fresh parmesan. " * 6], "sub": "", "intent": "",
                                          "date": "2024-01-01"}
    pages["http://shop.test/products/solar-battery-deal"] = {
        "title": "Solar battery storage deal - buy now", "paras": [
            "Buy now! Home solar battery storage at $499. Use code SAVE20 for a discount. "
            "Limited time offer, order now, add to cart. Coupon $599 $699 $799. " * 8],
        "sub": "payback", "intent": "", "date": "2025-06-01", "affiliate": True}
    pages["http://site3.test/files/battery-report.pdf"] = {
        "title": "Home solar battery storage degradation report (PDF)",
        "paras": ["home solar battery storage degradation report pdf"], "sub": "degradation",
        "intent": "evidence", "date": ""}
    pages["http://site7.test/private/report"] = {"title": "Solar battery private report",
                                                 "paras": [SUBTOPIC_TEXT["inverter"] * 4],
                                                 "sub": "inverter", "intent": "", "date": ""}
    return pages


def html_of(url: str, page: dict, corpus: dict) -> str:
    links = [u for u in corpus if u != url][:: max(1, len(corpus) // 6)][:6]
    if page.get("affiliate"):
        links += ["http://shop.test/go/battery?tag=aff-21"] * 5
    body = "".join(f"<p>{p}</p>" for p in page["paras"])
    hrefs = "".join(f'<a href="{l}">ref</a> ' for l in links)
    return (f"<html><head><title>{page['title']}</title><meta name='date' "
            f"content='{page['date']}'></head><body><article><h1>{page['title']}</h1>{body}"
            f"</article><footer>{hrefs}</footer></body></html>")


class FakeTransport:
    """Serveste corpusul: HTML, un PDF, robots.txt care interzice site7.test."""

    def __init__(self, corpus: dict):
        self.corpus = corpus
        self.calls: list[tuple[str, str, dict]] = []
        self.pdf_url = "http://site3.test/files/battery-report.pdf"

    def request(self, method, url, *, params=None, json_body=None, headers=None, timeout=20,
                max_bytes=15_000_000) -> Fetched:
        self.calls.append((method, url, params or {}))
        p = urlsplit(url)
        if p.path == "/robots.txt":
            body = b"User-agent: *\nDisallow: /private/\n" if p.netloc == "site7.test" else b""
            return Fetched(url, url, 200 if body else 404, {"content-type": "text/plain"}, body)
        if url == self.pdf_url:
            return Fetched(url, url, 200, {"content-type": "application/pdf"},
                           pdf_bytes("Home solar battery storage report: LFP degradation 2 "
                                     "percent per year measured over 5 years"))
        if url.startswith("http://slow.test"):
            return Fetched(url, error="timeout", detail="simulat")
        page = self.corpus.get(url)
        if not page:
            return Fetched(url, url, 404, {"content-type": "text/html"}, b"not found")
        return Fetched(url, url, 200, {"content-type": "text/html; charset=utf-8"},
                       html_of(url, page, self.corpus).encode())


def _kw(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", s.lower()) if len(w) > 3}


class FakeSearx(Source):
    name = "searxng"
    supports_pages = True

    def __init__(self, corpus: dict, extra_urls: list[str] | None = None):
        self.corpus = corpus
        self.extra = extra_urls or []
        self.queries: list[str] = []

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        self.queries.append(query)
        qk = _kw(query)
        scored = []
        for url, p in self.corpus.items():
            text = " ".join(p["paras"]) + " " + p["title"]
            s = len(qk & _kw(text))
            if s:
                scored.append((s, url))
        scored.sort(key=lambda x: (-x[0], x[1]))
        rnd = random.Random(query)
        rnd.shuffle(scored[5:])
        chunk = scored[(page - 1) * 12: page * 12]
        out = SearchOutcome()
        for i, (_, url) in enumerate(chunk, 1):
            p = self.corpus[url]
            out.results.append(RawResult(url=url + ("?utm_source=x" if i % 4 == 0 else ""),
                                         title=p["title"], snippet=" ".join(p["paras"])[:240],
                                         rank=i, engines=["google", "bing"][: 1 + i % 2],
                                         payload={"fake": True}))
        for u in self.extra:          # rezultate "zgomot" care apar oricum (ex. irelevante)
            p = self.corpus.get(u)
            out.results.append(RawResult(
                url=u, title=p["title"] if p else f"{TOPIC} thread",
                snippet=" ".join(p["paras"])[:240] if p else
                f"{TOPIC}: {INTENT_TEXT['experience']}", engines=["bing"]))
        if "debunked" in query:
            out.blocked = ["google"]
        return out


class FakeAcademic(Source):
    name = "openalex"
    kind = "academic"
    supports_pages = True

    def __init__(self):
        self.n = 0

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        self.n += 1
        if page > 1:
            return SearchOutcome()
        res = []
        for k in range(3):
            res.append(RawResult(
                url=f"https://doi.org/10.1234/solar.{abs(hash(query)) % 1000}.{k}",
                title=f"Field study of home solar battery storage performance {k}",
                snippet=("Abstract. We measured degradation of home solar battery storage in "
                         f"{40 + k} households over 4 years. Methods: data logging. Results: "
                         "capacity fade 2.1 percent per year; payback 11 years. Limitations."),
                published="2024-05-01", rank=k + 1, engines=["openalex"],
                source_type="academic", payload={"venue": "Journal of Energy Storage",
                                                 "cited_by_count": 999},
                refs=["https://openalex.org/W1", "https://openalex.org/W2"]))
        return SearchOutcome(results=res)

    def resolve(self, ids):
        return [RawResult(url=f"https://doi.org/10.9999/ref.{i}",
                          title=f"Referenced study on solar battery degradation {i}",
                          snippet="Home solar battery storage degradation reference study.",
                          engines=["openalex"], source_type="academic") for i in ids[:2]]


def fake_agentreach_runner(calls: list):
    def run(cmd, timeout):
        calls.append(cmd)
        if cmd[1] == "reddit" and cmd[2] == "search":
            return {"ok": True, "backend": "public-web", "items": [
                {"title": "My home solar battery after 3 years : r/solar",
                 "url": "https://www.reddit.com/r/solar/comments/abc123/my_battery/",
                 "author": "u/someone", "published_at": "2025-09-01T10:00:00Z",
                 "text": INTENT_TEXT["experience"] + " " + INTENT_TEXT["criticism"],
                 "raw": {"completeness": "search_results"}}]}, ""
        if cmd[1] == "youtube" and cmd[2] == "search":
            return None, "HTTP Error 429: Too Many Requests"
        return {"ok": True, "items": []}, ""
    return run
