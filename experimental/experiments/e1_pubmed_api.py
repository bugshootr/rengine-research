"""E1: cate dintre paginile PubMed ramase fara text au rezumat prin API-ul oficial NCBI.
Numai citire din baze; o singura cerere efetch, fara cheie si fara date personale."""
import re, sqlite3, urllib.parse, urllib.request, xml.etree.ElementTree as ET, statistics
from pathlib import Path
MAIN = Path(__file__).resolve().parent.parent.parent / "research-pipeline" / "bench"
ids = []
for name, rid in (("v4_hold", 1), ("v4_hold", 2), ("v4_smoke", 1)):
    db = sqlite3.connect(f"file:{MAIN / (name + '.db')}?mode=ro", uri=True)
    for (url,) in db.execute("SELECT s.url FROM documents d JOIN run_sources r ON r.source_id=d.source_id "
                             "JOIN sources s ON s.id=d.source_id WHERE r.run_id=? AND "
                             "d.reason IN ('text_scurt','fara_text') AND s.url LIKE '%ncbi%'", (rid,)):
        m = re.search(r"pubmed[^0-9]*/(\d{6,9})", url)
        if m:
            ids.append(m.group(1))
uniq = sorted(set(ids))
body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(uniq), "retmode": "xml", "tool": "research-eval"}).encode()
xml = urllib.request.urlopen(urllib.request.Request("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                             data=body, headers={"User-Agent": "research-eval"}), timeout=90).read()
words = {}
for art in ET.fromstring(xml):
    pmid = art.findtext(".//PMID")
    words[pmid] = len(" ".join("".join(a.itertext()) for a in art.findall(".//Abstract/AbstractText")).split())
ok = [words[i] for i in uniq if words.get(i, 0) >= 80]
print(f"pagini {len(ids)}, PMID distincte {len(uniq)} | intoarse {len(words)} | rezumat >=80 cuvinte: {len(ok)} "
      f"({len(ok) / len(uniq):.0%}) | fara rezumat: {sum(words.get(i, 0) == 0 for i in uniq)} "
      f"| mediana cuvinte: {statistics.median(ok) if ok else 0}")
