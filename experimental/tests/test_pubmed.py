"""Rezumate PubMed prin API-ul NCBI. Fara retea."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine import config as C  # noqa: E402
from rengine import llm, pubmed  # noqa: E402
from rengine.extract import Extractor  # noqa: E402
from rengine.net import Fetched  # noqa: E402
from rengine.screen import Screener  # noqa: E402
from rengine.store import Store  # noqa: E402


def article(pmid, sections=(("BACKGROUND", "Creatine was studied."), ("RESULTS", "Strength rose 8 percent.")),
            retracted=False, references=("99999999",)):
    abstract = "".join(f'<AbstractText Label="{l}" NlmCategory="{l}">{t}</AbstractText>' if l else
                       f"<AbstractText>{t}</AbstractText>" for l, t in sections)
    abstract = f"<Abstract>{abstract}</Abstract>" if sections else ""
    notice = ('<CommentsCorrectionsList><CommentsCorrections RefType="RetractionIn"><PMID>11</PMID>'
              "</CommentsCorrections></CommentsCorrectionsList>") if retracted else ""
    refs = "".join(f'<Reference><ArticleIdList><ArticleId IdType="pubmed">{r}</ArticleId></ArticleIdList>'
                   "</Reference>" for r in references)
    return f"""<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID><Article>
<Journal><JournalIssue><Volume>12</Volume><Issue>3</Issue><PubDate><Year>2021</Year><Month>Mar</Month>
<Day>5</Day></PubDate></JournalIssue><Title>Journal of Tests</Title></Journal>
<ArticleTitle>Effect of <i>creatine</i> {pmid}</ArticleTitle><Pagination><MedlinePgn>1-9</MedlinePgn></Pagination>
{abstract}<AuthorList><Author><LastName>Pop</LastName><ForeName>Ana</ForeName></Author>
<Author><CollectiveName>Test Group</CollectiveName></Author></AuthorList><Language>eng</Language>
<PublicationTypeList><PublicationType>Journal Article</PublicationType></PublicationTypeList></Article>
{notice}</MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType="pubmed">{pmid}</ArticleId>
<ArticleId IdType="doi">10.1/{pmid}</ArticleId><ArticleId IdType="pmc">PMC{pmid}</ArticleId></ArticleIdList>
<ReferenceList>{refs}</ReferenceList></PubmedData></PubmedArticle>"""


def xml(*arts):
    return ('<?xml version="1.0"?><PubmedArticleSet>' + "".join(arts) + "</PubmedArticleSet>").encode()


class FakeHttp:
    """Raspunde cu cate un articol pentru fiecare ID cerut, sau cu raspunsurile date."""

    def __init__(self, *answers, **kinds):
        self.answers, self.calls, self.kinds = list(answers), [], kinds

    def request(self, method, url, params=None, **kw):
        self.calls.append((url, dict(params)))
        if self.answers:
            a = self.answers.pop(0)
            if isinstance(a, Fetched):
                return a
            return Fetched(url, status=200, content=a)
        return Fetched(url, status=200, content=xml(*[article(i, **self.kinds)
                                                      for i in params["id"].split(",")]))


class Clock:
    t = 1_000_000.0

    def __call__(self):
        return self.t


def fresh_cfg(**source_cfg):
    cfg = C.load_profile("default")
    cfg["sources"].update(shared_state_dir=tempfile.mkdtemp())
    cfg["sources"].update(source_cfg)
    return cfg


def limited(after="120"):
    return Fetched("u", status=429, headers={"retry-after": after}, error="http_429")


class TestIds(unittest.TestCase):
    def test_only_pubmed_record_urls(self):
        ok = {"https://pubmed.ncbi.nlm.nih.gov/12345678/": "12345678",
              "https://pubmed.ncbi.nlm.nih.gov/123?dopt=Abstract": "123",
              "https://www.ncbi.nlm.nih.gov/pubmed/7654321": "7654321"}
        for url, pmid in ok.items():
            self.assertEqual(pubmed.pmid_of(url), pmid, url)
        for url in ("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC123456/",
                    "https://pmc.ncbi.nlm.nih.gov/articles/PMC123456/",
                    "https://pubmed.ncbi.nlm.nih.gov/?term=creatine",
                    "https://www.ncbi.nlm.nih.gov/books/NBK25497/",
                    "https://evil.example/pubmed.ncbi.nlm.nih.gov/123/", ""):
            self.assertIsNone(pubmed.pmid_of(url), url)


class TestFetch(unittest.TestCase):
    def test_batches_identifies_itself_and_sends_no_email_by_default(self):
        http = FakeHttp()
        records, errors = pubmed.PubMed(fresh_cfg(), http).fetch([str(i) for i in range(1, 451)])
        self.assertEqual([len(p["id"].split(",")) for _, p in http.calls], [200, 200, 50])
        self.assertEqual((len(records), errors), (450, {}))
        for url, params in http.calls:
            self.assertEqual(url, pubmed.EFETCH)
            self.assertEqual(params["tool"], "rengine-research")
            self.assertNotIn("email", params)

    def test_structured_sections_and_metadata(self):
        r = pubmed.PubMed(fresh_cfg(), FakeHttp()).fetch(["42"])[0]["42"]
        self.assertEqual([s["label"] for s in r["sections"]], ["BACKGROUND", "RESULTS"])
        self.assertEqual(r["title"], "Effect of creatine 42")
        self.assertEqual(r["authors"], ["Pop Ana", "Test Group"])
        self.assertEqual((r["journal"], r["volume"], r["pages"], r["date"], r["doi"], r["pmcid"]),
                         ("Journal of Tests", "12", "1-9", "2021-03-05", "10.1/42", "PMC42"))
        self.assertFalse(r["retracted"])
        doc = pubmed.document({"id": 1, "url": "https://pubmed.ncbi.nlm.nih.gov/42/"}, r)
        self.assertEqual((doc["status"], doc["reason"], doc["method"]),
                         ("partial", "doar_rezumat", "pubmed-efetch"))
        self.assertIn("RESULTS: Strength rose 8 percent.", doc["text"])
        self.assertEqual(doc["meta"]["evidence_level"], "abstract")
        self.assertEqual(doc["meta"]["provenance"]["pmid"], "42")
        self.assertIn(b"<PMID>42</PMID>", doc["raw"])

    def test_cache_is_shared_and_prevents_second_request(self):
        cfg, clock = fresh_cfg(pubmed_cache_days=30), Clock()
        pubmed.PubMed(cfg, FakeHttp(), clock).fetch(["1", "2"])
        http = FakeHttp()
        records, _ = pubmed.PubMed(cfg, http, clock).fetch(["2", "1", "1"])
        self.assertEqual(http.calls, [])
        self.assertTrue(records["1"]["cached"])
        pubmed.PubMed(cfg, http, clock).fetch(["1", "3"])
        self.assertEqual(http.calls[-1][1]["id"], "3")
        clock.t += 31 * 86400
        pubmed.PubMed(cfg, http, clock).fetch(["1"])
        self.assertEqual(http.calls[-1][1]["id"], "1")

    def test_missing_abstract_and_unknown_id(self):
        http = FakeHttp(xml(article("1", sections=())))
        records, errors = pubmed.PubMed(fresh_cfg(), http).fetch(["1", "2"])
        self.assertEqual(errors, {})
        src = {"id": 1, "url": "https://pubmed.ncbi.nlm.nih.gov/1/"}
        doc = pubmed.document(src, records["1"])
        self.assertEqual((doc["status"], doc["reason"]), ("failed", "fara_rezumat"))
        self.assertEqual(doc["meta"]["journal"], "Journal of Tests")     # metadatele raman
        self.assertIsNone(records["2"])
        self.assertEqual(pubmed.document(src, records["2"])["reason"], "pmid_negasit")

    def test_mismatched_identifiers_are_never_attached(self):
        # raspunsul contine alt articol; PMID-ul cerut apare doar in lista de referinte
        http = FakeHttp(xml(article("555", references=("1",))))
        records, _ = pubmed.PubMed(fresh_cfg(), http).fetch(["1"])
        self.assertIsNone(records["1"])
        self.assertNotIn("555", records)

    def test_malformed_responses_are_not_cached(self):
        cfg = fresh_cfg()
        for bad in (b"<PubmedArticleSet><Pubmed", b"<html><body>error</body></html>",
                    b"<eFetchResult><ERROR>x</ERROR></eFetchResult>", b""):
            records, errors = pubmed.PubMed(cfg, FakeHttp(bad)).fetch(["7"])
            self.assertEqual((records, errors), ({}, {"7": "pubmed_raspuns_invalid"}), bad)
        http = FakeHttp()
        self.assertEqual(pubmed.PubMed(cfg, http).fetch(["7"])[0]["7"]["pmid"], "7")
        self.assertEqual(len(http.calls), 1)

    def test_server_error_keeps_ids_pending(self):
        records, errors = pubmed.PubMed(fresh_cfg(), FakeHttp(
            Fetched("u", status=500, error="http_500"))).fetch(["7"])
        self.assertEqual((records, errors), ({}, {"7": "pubmed_eroare"}))

    def test_rate_limit_stops_later_batches_and_is_shared(self):
        cfg, clock = fresh_cfg(pubmed_batch=2), Clock()
        http = FakeHttp(limited("120"))
        api = pubmed.PubMed(cfg, http, clock)
        records, errors = api.fetch(["1", "2", "3", "4", "5"])
        self.assertEqual((len(http.calls), records, set(errors.values())),
                         (1, {}, {"rate_limited_ncbi"}))
        self.assertAlmostEqual(api.cooldowns.remaining("ncbi"), 120, delta=1)
        other = FakeHttp()
        self.assertEqual(len(pubmed.PubMed(cfg, other, clock).fetch(["1"])[1]), 1)
        self.assertEqual(other.calls, [])
        clock.t += 121
        self.assertEqual(pubmed.PubMed(cfg, other, clock).fetch(["1"])[0]["1"]["pmid"], "1")


class TestPipeline(unittest.TestCase):
    def make(self, cfg, n=3):
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        rid = st.create_run(st.project("p"), "creatine", "creatine strength", json.dumps(cfg))
        srcs = []
        for i in range(1, n + 1):
            url = f"https://pubmed.ncbi.nlm.nih.gov/{i}/"
            sid, _ = st.upsert_source(url, url, "pubmed.ncbi.nlm.nih.gov", f"a{i}", "academic")
            st.link_run_source(rid, sid, "search", 1)
            srcs.append({"id": sid, "url": url, "domain": "pubmed.ncbi.nlm.nih.gov",
                         "source_type": "academic"})
        return st, rid, srcs

    def docs(self, st):
        return [dict(r) for r in st.q("SELECT * FROM documents ORDER BY source_id")]

    def test_one_request_for_all_sources_and_reuse_from_other_database(self):
        cfg, http = fresh_cfg(), FakeHttp()
        st, _, srcs = self.make(cfg)
        stats = Extractor(cfg, st, http).run(srcs)
        self.assertEqual((len(http.calls), stats["partial"]), (1, 3))
        d = self.docs(st)[0]
        self.assertEqual((d["method"], d["reason"], d["published"][:10], d["author"]),
                         ("pubmed-efetch", "doar_rezumat", "2021-03-05", "Pop Ana; Test Group"))
        self.assertTrue(d["raw_sha"])
        self.assertEqual(json.loads(d["meta"])["sections"][1]["label"], "RESULTS")
        st2, _, srcs2 = self.make(cfg)
        Extractor(cfg, st2, http).run(srcs2)
        self.assertEqual(len(http.calls), 1)
        self.assertTrue(json.loads(self.docs(st2)[0]["meta"])["provenance"]["from_cache"])

    def test_old_cookie_page_is_replaced_but_new_abstract_is_reused(self):
        cfg, http = fresh_cfg(), FakeHttp()
        st, _, srcs = self.make(cfg, 1)
        ex = Extractor(cfg, st, http)
        ex.save({"source_id": srcs[0]["id"], "url": srcs[0]["url"], "status": "partial",
                 "reason": "text_scurt", "method": "trafilatura", "text": "Cookies must be enabled"})
        ex.run(srcs)
        self.assertEqual(self.docs(st)[0]["method"], "pubmed-efetch")
        self.assertEqual(ex.run(srcs)["reused"], 1)

    def test_rate_limited_document_waits_for_the_cooldown(self):
        cfg, http = fresh_cfg(), FakeHttp(limited("600"))
        st, _, srcs = self.make(cfg, 1)
        Extractor(cfg, st, http).run(srcs)
        self.assertEqual(self.docs(st)[0]["reason"], "rate_limited_ncbi")
        ex = Extractor(cfg, st, http)
        self.assertEqual(ex.run(srcs)["reused"], 1)
        self.assertEqual(len(http.calls), 1)
        ex.cooldowns.clock = lambda: 4e9
        ex.pubmed.cooldowns.clock = lambda: 4e9
        ex.run(srcs)
        self.assertEqual(self.docs(st)[0]["method"], "pubmed-efetch")

    def test_abstract_is_labelled_and_never_replaces_full_text(self):
        abstract = {"id": 1, "method": "pubmed-efetch", "published": "2020-01-01", "words": 250}
        full = {"id": 2, "method": "trafilatura", "published": "", "words": 4000}
        self.assertEqual(min((abstract, full), key=Screener._origin_order), full)
        self.assertIn("DOAR REZUMAT", llm.extraction_label({"method": "pubmed-efetch",
                                                            "status": "partial"}))
        self.assertEqual(llm.extraction_label({"method": "trafilatura", "status": "complete"}),
                         "complete")


if __name__ == "__main__":
    unittest.main()
