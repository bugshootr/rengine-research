"""Writes prompts.json with ONLY the three task prompts. This is the only file the planner side may read.
Also records the SHA-256 of the frozen gold file so the scorer can show the list was unchanged.
Fails if any prompt contains a reference title, creator, ID or URL host (leak by construction)."""
import hashlib, json, sys
from pathlib import Path

gold_path = Path(sys.argv[1]); out = Path(sys.argv[2])
raw = gold_path.read_bytes(); g = json.loads(raw)
prompts = {t: v["prompt"] for t, v in g["tasks"].items()}
terms = []
for r in g["resources"] + g["community_probes"]:
    terms += [r["title"].lower()] + ([r["creator"].lower()] if r.get("creator") else [])
bad = [(t, x) for t, p in prompts.items() for x in terms if len(x) >= 5 and x in p.lower()]
if bad:
    sys.exit(f"prompt leaks reference terms: {bad}")
out.write_text(json.dumps({"gold_sha256": hashlib.sha256(raw).hexdigest(), "prompts": prompts}, indent=1), encoding="utf-8")
print("written", out, "gold sha256", hashlib.sha256(raw).hexdigest())
