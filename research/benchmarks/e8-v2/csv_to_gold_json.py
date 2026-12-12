"""Evaluator-side helper: turn the private gold-v2.csv into the JSON that score_discovery.py reads.
The CSV itself is NOT in this repository. Run this only on the evaluator's machine and never commit the output.

    python csv_to_gold_json.py gold-v2.csv prompts-v2.json gold-v2.json
"""
import csv, hashlib, json, re, sys

csv_path, prompts_path, out = sys.argv[1:4]
raw = open(csv_path, "rb").read()
prompts = json.load(open(prompts_path, encoding="utf-8"))["tasks"]


def ident(url):
    m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})", url)
    if m:
        return "youtube:" + m.group(1)
    m = re.search(r"reddit\.com/r/[^/]+/comments/(\w+)", url)
    if m:
        return "reddit:" + m.group(1)
    return re.sub(r"^https?://(www\.)?", "", url)


res, com = [], []
for r in csv.DictReader(raw.decode("utf-8").splitlines()):
    rec = dict(id=r["id"], topic=r["topic"], title=r["title"], creator=r["creator"], format=r["format"],
               access=r["access"], canonical_url=r["canonical_url"],
               identifiers=[ident(r["canonical_url"])] + r["aliases"].split(),
               verification="URL returned by an external web search on 2026-12-12; content not read in full")
    (com if r["format"] == "reddit_discussion" else res).append(rec)
gold = dict(version="2.0", frozen_date="2026-12-12", source_csv_sha256=hashlib.sha256(raw).hexdigest(),
            tasks={k: dict(prompt=v) for k, v in prompts.items()}, resources=res, community_probes=com)
json.dump(gold, open(out, "w", encoding="utf-8"), indent=1, sort_keys=True, ensure_ascii=False)
print(len(res), "resources,", len(com), "community probes, csv sha256", gold["source_csv_sha256"])
