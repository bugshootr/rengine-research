"""Offline baseline and adjudicated extraction scoring. Run from any directory."""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "experimental"))
from rengine.embed import LexicalEmbedder, cosine
from rengine.llm import quote_in_text, relevant_excerpt, split_passages


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def manifest(path):
    corpus = read(path)
    sources = {}
    for row in corpus["sources"]:
        source_id = row["id"]
        if source_id in sources:
            raise ValueError(f"duplicate source ID {source_id}")
        filler = corpus.get("fillers", {}).get(source_id)
        text = row["text"]
        if filler:
            text = text.replace("[FILLER]", " ".join([filler["sentence"]] * filler["count"]))
        sources[source_id] = text
    return corpus["objective"], sources


def reference_spans(reference, sources):
    spans = {}
    for unit in reference["units"]:
        for source_id, quote in unit["occurrences"]:
            text = sources[source_id]
            if text.count(quote) != 1:
                raise ValueError(f"ambiguous or missing reference string in {source_id}")
            start = text.index(quote)
            spans[unit["id"], source_id] = (start, start + len(quote))
    return spans


def coverage(reference, retained):
    units = {unit for unit, _ in retained}
    return {
        "units": len(units),
        "units_total": len(reference["units"]),
        "missing_units": [u["id"] for u in reference["units"] if u["id"] not in units],
        "occurrences": len(retained),
        "occurrences_total": sum(len(u["occurrences"]) for u in reference["units"]),
        "rare_units": sum(u["id"] in units for u in reference["units"] if u.get("rare")),
        "rare_total": sum(bool(u.get("rare")) for u in reference["units"]),
        "contradictions": sum(a in units and b in units for a, b in reference["contradictions"]),
        "contradictions_total": len(reference["contradictions"]),
    }


def exact_windows(text):
    words = list(re.finditer(r"\S+", text))
    return [text[words[i].start():words[min(i+89, len(words)-1)].end()]
            for i in range(0, len(words), 70)]


def score_predictions(reference, spans, sources, rows):
    """Match manually adjudicated unit IDs, then require a supporting exact span."""
    states = {}
    retained = set()
    unmatched = bad_span = exact = proposals = supporting = context_errors = 0
    novel = []
    for row in rows:
        source_id = row["id"]
        state = row["state"]
        claims = row.get("claims", [])
        if (source_id not in sources or source_id in states
                or state not in {"succeeded", "empty", "failed", "pending"}
                or bool(claims) != (state == "succeeded")):
            raise ValueError(f"invalid or repeated result row for {source_id}")
        states[source_id] = state
        for claim in claims:
            proposals += 1
            text = sources[source_id]
            left, right = claim.get("start"), claim.get("end")
            has_exact_span = (type(left) is int and type(right) is int
                              and 0 <= left < right <= len(text)
                              and claim.get("quote") == text[left:right])
            exact += bool(has_exact_span)
            if not has_exact_span:
                bad_span += 1
            unit = claim.get("unit")
            if unit is None:
                unmatched += 1
                if claim.get("adjudication") == "novel_supported" and has_exact_span:
                    novel.append({"id": source_id, **claim})
                continue
            key = (unit, source_id)
            expected = spans.get(key)
            if not expected or claim.get("context_ok") is not True:
                context_errors += 1
            elif has_exact_span and left <= expected[0] and right >= expected[1]:
                retained.add(key)
                supporting += 1
    return coverage(reference, retained) | {
        "states": {state: sum(states.get(s, "pending") == state for s in sources)
                   for state in ("succeeded", "empty", "failed", "pending")},
        "proposals": proposals, "exact_spans": exact, "bad_spans": bad_span,
        "context_errors": context_errors, "known_supported_proposals": supporting,
        "unmatched": unmatched, "novel_supported_for_pooled_review": novel,
        "known_supported_precision": supporting / proposals if proposals else None,
    }


def component_results(objective, sources, reference):
    embed = LexicalEmbedder()
    query = embed.encode([objective])
    excerpts = {key: relevant_excerpt(text, "", query, embed.encode, 2500)
                for key, text in sources.items()}
    original = {key: [part for _, part in split_passages(text)] for key, text in sources.items()}
    full = {key: exact_windows(text) for key, text in sources.items()}
    views = {"review_excerpt": {key: value.split("[...]") for key, value in excerpts.items()},
             "review_windows": original, "exact_windows": full}
    views["excerpt_plus_exact_windows"] = {key: views["review_excerpt"][key] + full[key]
                                           for key in sources}
    results = {}
    for arm, view in views.items():
        retained = {(unit["id"], sid) for unit in reference["units"]
                    for sid, quote in unit["occurrences"]
                    if any(quote in part for part in view[sid])}
        results[arm] = coverage(reference, retained) | {
            "characters": sum(len(part) for parts in view.values() for part in parts),
            "pieces": sum(map(len, view.values())),
        }
    first_claim = {}
    for unit in reference["units"]:
        for sid, quote in unit["occurrences"]:
            first_claim.setdefault(sid, quote.split(" I copied")[0])
    # The numerical pair must isolate the number, rather than the shared preceding hedge.
    for sid in ("g", "h"):
        first_claim[sid] = sources[sid].split(". ")[1]
    pair_scores = []
    for a, b, label in reference["pairs"]:
        va, vb = embed.encode([first_claim[a], first_claim[b]])
        pair_scores.append({"ids": [a, b], "label": label, "cosine": cosine(va, vb)})
    for level in (.8, .9, .95, .99):
        for row in pair_scores:
            row.setdefault("links_at", {})[str(level)] = row["cosine"] >= level
    text = sources["i"]
    true_quote = reference["units"][9]["occurrences"][0][1]
    probes = {
        "verbatim": (true_quote, text),
        "altered_case_accent_spacing": (true_quote.upper().replace("É", "E").replace("  ", " "), text),
        "invented_negation": (true_quote.replace("reduced", "did not reduce"), text),
        "embedded_inside_word": ("fix the green roller", "Prefix the green roller with a tag."),
        "true_short_quote": ("damp stock only", sources["d"]),
    }
    return {"span_availability": results, "lexical_pair_scores": pair_scores,
            "quote_probes": {name: {"engine": quote_in_text(q, t), "substring": q in t}
                             for name, (q, t) in probes.items()}}


def peak_rss_kib():
    if platform.system() != "Linux":
        return None
    import resource
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path, help="Adjudicated JSON array")
    parser.add_argument("--corpus", type=Path, default=HERE / "fixture.json")
    parser.add_argument("--reference", type=Path, default=HERE / "reference.json")
    args = parser.parse_args()
    objective, sources = manifest(args.corpus)
    reference = read(args.reference)
    spans = reference_spans(reference, sources)
    wall, cpu = time.perf_counter(), time.process_time()
    if args.predictions:
        result = score_predictions(reference, spans, sources, read(args.predictions))
    elif args.corpus == HERE / "fixture.json" and args.reference == HERE / "reference.json":
        result = component_results(objective, sources, reference)
    else:
        parser.error("external corpus scoring requires --predictions and --reference")
    result.update(peak_rss_kib=peak_rss_kib(), wall_seconds=time.perf_counter()-wall, cpu_seconds=time.process_time()-cpu,
                  python=platform.python_version(), platform=platform.system(),
                  corpus_sha256=hashlib.sha256(args.corpus.read_bytes()).hexdigest(),
                  reference_sha256=hashlib.sha256(args.reference.read_bytes()).hexdigest(),
                  records=len(sources), input_utf8_bytes=sum(len(t.encode()) for t in sources.values()))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
