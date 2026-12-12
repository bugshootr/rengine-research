"""E3: can a small local model tell whether a quote supports a claim?

Pairs are built from the stored claims (Romanian) and their verbatim-checked quotes (English):
  stored    the pair as the earlier LLM review wrote it (assumed supported; NOT hand-checked)
  number    one number in the claim changed, so the quote no longer backs it
  negation  "nu" added to or removed from the claim
  swapped   the claim next to a quote from another source of the same run
The three altered kinds are unsupported by construction. No LLM is used here. Because `stored` was
not hand-checked, its flag rate is an upper bound on false alarms only if the claims are right.

Rules fixed in advance: flag when P(entailment) < 0.5 (primary), or when the model says
contradiction (alternative). Go rule from the plan: catches >=60% of unsupported claims with
<=10% false alarms. Free checks (numbers, negation words) are measured on the same pairs.

  python e3_entailment.py      (needs onnxruntime and tokenizers; model in experiments/oss/models)
"""
from __future__ import annotations

import collections
import hashlib
import json
import random
import re
import time

from common import ENGINE, MAIN, RESULTS, RUNS, peak_rss_mb

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

from rengine.store import Store

MODEL = ENGINE / "experiments" / "oss" / "models" / "mdeberta-xnli"
SHA256 = "27c39e884c14b03cf46cfc5485971b6db70ff330220d93dfe729c63fde43af0e"
SEED, PER_KIND = 17, 300
NEG_RO = re.compile(r"\b(nu|fără|niciun|nicio|nici|niciodată)\b", re.I)
NEG_EN = re.compile(r"\b(not|no|never|without|neither|nor|none|cannot)\b|n['’]t\b", re.I)
VERBS = re.compile(r"\b(este|sunt|poate|pot|are|au|a|arată|susține|susțin|reduce|reduc|crește|cresc|"
                   r"îmbunătățește|îmbunătățesc|recomandă|oferă|există|duce|duc|afectează|necesită|"
                   r"depinde|funcționează|scade|scad|ajută|influențează|rămâne|rămân)\b")
NUM = re.compile(r"\d+(?:[.,]\d+)*")


def canon(n):
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", n):
        return re.sub(r"[.,]", "", n)
    return n.replace(",", ".")


def numbers(s):
    return {canon(n) for n in NUM.findall(s)}


def alter_number(claim, quote, rnd):
    shared = [m for m in NUM.finditer(claim) if canon(m.group()) in numbers(quote)]
    if not shared:
        return None
    m = rnd.choice(shared)
    value = canon(m.group())
    for _ in range(20):
        if "." in value:
            new = f"{float(value) * rnd.choice([0.5, 1.7, 2.3]) + 0.4:.1f}"
        else:
            v = int(value)
            new = str(max(1, int(v * rnd.choice([0.5, 1.6, 2.5])) + rnd.choice([1, 3, 7])))
        if new not in numbers(quote) and new != value:
            return claim[:m.start()] + new.replace(".", ",") + claim[m.end():]
    return None


def flip_negation(claim):
    if re.search(r"\bnu\s+", claim, re.I):
        return re.sub(r"\bnu\s+", "", claim, count=1, flags=re.I)
    found = list(VERBS.finditer(claim))
    if not found:
        return None
    at = found[-1].start()          # the last verb: usually the assertion, not "the article says"
    return claim[:at] + "nu " + claim[at:]


def around(title, doc, quote, pad=60):
    """Title plus the quote with `pad` words on each side, from the stored full text."""
    words = (doc or "").split()
    low = [re.sub(r"\W+", "", w).lower() for w in words]
    q = [w for w in (re.sub(r"\W+", "", w).lower() for w in quote.split()) if w]
    head = q[:4]
    for i in range(len(low) - len(head) + 1):
        if low[i:i + len(head)] == head:
            return f"{title}. " + " ".join(words[max(0, i - pad):i + len(q) + pad])
    return f"{title}. {quote}"


def build_pairs():
    claims = []
    for name, stem, rid in RUNS:
        st = Store(MAIN / "bench" / f"{stem}.db")
        for r in st.q("SELECT c.source_id, c.text, c.quote, s.title, d.text AS doc FROM claims c "
                      "JOIN sources s ON s.id=c.source_id JOIN documents d ON d.source_id=c.source_id "
                      "WHERE c.run_id=? AND c.quote_verified=1 ORDER BY c.id", (rid,)):
            claims.append({"run": name, "source": r["source_id"], "claim": r["text"], "quote": r["quote"],
                           "context": around(r["title"], r["doc"], r["quote"])})
        st.db.close()
    rnd = random.Random(SEED)
    pairs = [{**c, "kind": "stored"} for c in claims]
    order = claims[:]
    rnd.shuffle(order)
    count = collections.Counter()
    for c in order:
        for kind in ("number", "negation", "swapped"):
            if count[kind] >= PER_KIND:
                continue
            new = dict(c, kind=kind)
            if kind == "number":
                new["claim"] = alter_number(c["claim"], c["quote"], rnd)
            elif kind == "negation":
                new["claim"] = flip_negation(c["claim"])
            else:
                others = [o for o in claims if o["run"] == c["run"] and o["source"] != c["source"]]
                other = rnd.choice(others)
                new["quote"], new["context"] = other["quote"], other["context"]
            if new["claim"]:
                pairs.append(new)
                count[kind] += 1
    return pairs


def predict(pairs, premise="quote"):
    digest = hashlib.sha256((MODEL / "model_quantized.onnx").read_bytes()).hexdigest()
    if digest != SHA256:
        raise SystemExit("model file does not match the recorded sha256")
    tok = Tokenizer.from_file(str(MODEL / "tokenizer.json"))
    tok.enable_truncation(max_length=512)
    tok.no_padding()
    t0 = time.time()
    sess = ort.InferenceSession(str(MODEL / "model_quantized.onnx"), providers=["CPUExecutionProvider"])
    load_s = time.time() - t0
    names = [i.name for i in sess.get_inputs()]
    labels = json.loads((MODEL / "config.json").read_text())["id2label"]
    assert [labels[str(i)] for i in range(3)] == ["entailment", "neutral", "contradiction"]
    t0 = time.time()
    for p in pairs:                        # one at a time: no padding effects on the quantised model
        enc = tok.encode(p[premise], p["claim"])
        feed = {"input_ids": np.array([enc.ids], np.int64),
                "attention_mask": np.array([enc.attention_mask], np.int64)}
        if "token_type_ids" in names:
            feed["token_type_ids"] = np.array([enc.type_ids], np.int64)
        logits = sess.run(None, feed)[0][0]
        e = np.exp(logits - logits.max())
        p["p" if premise == "quote" else "pc"] = [float(x) for x in e / e.sum()]
    return load_s, time.time() - t0


def rates(pairs, flag):
    out = {}
    for kind in ("stored", "number", "negation", "swapped"):
        sub = [p for p in pairs if p["kind"] == kind]
        out[kind] = {"n": len(sub), "flagged_pct": round(100 * sum(map(flag, sub)) / len(sub), 1)}
    bad = [out[k]["flagged_pct"] for k in ("number", "negation", "swapped")]
    out["unsupported_caught_pct_mean_of_kinds"] = round(sum(bad) / 3, 1)
    out["false_alarm_pct"] = out["stored"]["flagged_pct"]
    out["go"] = bool(out["unsupported_caught_pct_mean_of_kinds"] >= 60 and out["false_alarm_pct"] <= 10)
    return out


def main():
    pairs = build_pairs()
    load_s, run_s = predict(pairs)
    free_num = lambda p: bool(numbers(p["claim"]) - numbers(p["quote"]))
    free_neg = lambda p: bool(NEG_RO.search(p["claim"])) != bool(NEG_EN.search(p["quote"]))
    model = lambda p: p["p"][0] < 0.5
    contra = lambda p: p["p"][2] >= max(p["p"][0], p["p"][1])
    rules = {
        "model P(entail)<0.5": model,
        "model says contradiction": contra,
        "free numbers": free_num,
        "free negation words": free_neg,
        "free numbers or negation": lambda p: free_num(p) or free_neg(p),
        "model contradiction or free numbers": lambda p: contra(p) or free_num(p),
        "model P(entail)<0.5 or free numbers": lambda p: model(p) or free_num(p),
    }
    out = {"pairs": dict(collections.Counter(p["kind"] for p in pairs)),
           "rules": {n: rates(pairs, f) for n, f in rules.items()}}
    # exploratory: the threshold on P(entailment) that would give at most 10% flags on stored pairs
    stored = sorted(p["p"][0] for p in pairs if p["kind"] == "stored")
    thr = stored[int(0.10 * len(stored))]
    out["exploratory_threshold_at_10pct_false_alarm"] = {"threshold": round(thr, 6),
                                                         **rates(pairs, lambda p: p["p"][0] < thr)}
    out["model_label_share_pct"] = {
        kind: {lab: round(100 * sum(int(np.argmax(p["p"])) == i for p in pairs if p["kind"] == kind)
                          / max(1, sum(p["kind"] == kind for p in pairs)), 1)
               for i, lab in enumerate(("entailment", "neutral", "contradiction"))}
        for kind in ("stored", "number", "negation", "swapped")}

    # exploratory, added after the quote-only result: title and surrounding text as the premise
    _, context_s = predict(pairs, "context")
    out["exploratory_context_premise"] = {
        "model P(entail)<0.5": rates(pairs, lambda p: p["pc"][0] < 0.5),
        "model says contradiction": rates(pairs, lambda p: p["pc"][2] >= max(p["pc"][0], p["pc"][1])),
        "inference_seconds": round(context_s, 1),
        "context_found_pct": round(100 * sum(p["context"].split(". ", 1)[-1] != p["quote"] for p in pairs) / len(pairs), 1),
    }

    # effect on the stored runs: claims a gate would withhold, and conclusions left without support
    effect = {}
    for name, stem, rid in RUNS:
        sub = [p for p in pairs if p["kind"] == "stored" and p["run"] == name]
        effect[name] = {"claims": len(sub), "flagged_model": sum(map(model, sub)),
                        "flagged_contradiction": sum(map(contra, sub)), "flagged_free": sum(free_num(p) or free_neg(p) for p in sub)}
    out["stored_runs"] = effect
    out["resources"] = {"model_load_seconds": round(load_s, 1), "inference_seconds": round(run_s, 1),
                        "pairs_per_second": round(len(pairs) / run_s, 1), "model_mb": 339,
                        "peak_rss_mb": round(peak_rss_mb())}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "e3_entailment.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))


main()
