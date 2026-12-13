"""Produce aggregate-only development results from private runs and references."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from run import CONFIG, load_corpus


def read(path):
    return json.loads(path.read_bytes())


def unit_counts(reference, recovered):
    units = reference["units"]
    return {
        "units": sum(unit["id"] in recovered for unit in units),
        "units_total": len(units),
        "rare": sum(unit.get("rare", False) and unit["id"] in recovered for unit in units),
        "rare_total": sum(unit.get("rare", False) for unit in units),
        "scope_contrasts_both_sides": sum(a in recovered and b in recovered
                                         for a, b in reference["scope_contrasts"]),
        "scope_contrasts_total": len(reference["scope_contrasts"]),
        "direct_contradictions_both_sides": sum(a in recovered and b in recovered
                                               for a, b in reference["direct_contradictions"]),
        "direct_contradictions_total": len(reference["direct_contradictions"]),
    }


def score(reference, sources, runs):
    states = Counter()
    spans = {}
    seen = set()
    emitted = exact = 0
    for run in runs:
        rows = run["predictions"]
        if len(rows) != len(sources) or {row["id"] for row in rows} != set(sources):
            raise ValueError("Prediction rows do not account for every input record")
        states.update(row["state"] for row in rows)
        for row in rows:
            text = sources[row["id"]]
            for claim in row["claims"]:
                left, right = claim["start"], claim["end"]
                identity = (row["id"], left, right, claim["quote"], claim["category"])
                if identity in seen:
                    continue
                seen.add(identity)
                emitted += 1
                if type(left) is int and type(right) is int and 0 <= left < right <= len(text):
                    if text[left:right] == claim["quote"]:
                        exact += 1
                        spans.setdefault(row["id"], []).append((left, right))
    full, qualifiers, overlaps = set(), set(), set()
    for unit in reference["units"]:
        for left, right in spans.get(unit["source_id"], []):
            if left <= unit["start"] and right >= unit["end"]:
                full.add(unit["id"])
            if left <= unit["qualifier_start"] and right >= unit["qualifier_end"]:
                qualifiers.add(unit["id"])
            if max(left, unit["start"]) < min(right, unit["end"]):
                overlaps.add(unit["id"])
    return unit_counts(reference, full) | {
        "qualifier_spans": len(qualifiers), "qualifier_spans_total": len(reference["units"]),
        "evidence_spans_with_any_overlap": len(overlaps),
        "unique_proposals": emitted, "exact_proposals": exact,
        "record_arm_states": dict(states),
    }



def expand_paragraphs(run, sources):
    """Expand within target body only. Record and preserve all initial candidates."""
    output = []
    for row in run["predictions"]:
        text = sources[row["id"]]
        breaks = [(0, 0), *((m.start(), m.end()) for m in re.finditer(r"\n[ \t]*\n[ \t]*", text)),
                  (len(text), len(text))]
        passages = [(previous[1], following[0]) for previous, following in zip(breaks, breaks[1:])]
        starts = set()
        for claim in row["claims"]:
            left, right = claim["start"], claim["end"]
            if left is None or text[left:right] != claim["quote"]:
                continue
            starts.update((a, b) for a, b in passages if a <= left and right <= b)
        claims = [{"start": a, "end": b, "quote": text[a:b], "category": "context passage"}
                  for a, b in sorted(starts)]
        output.append({"id": row["id"], "state": "succeeded" if claims else row["state"], "claims": claims})
    return {"predictions": output}


def passage_budget(arm, reference):
    count = supported = chars = 0
    for row in arm["predictions"]:
        for passage in row["claims"]:
            count += 1
            chars += len(passage["quote"])
            supported += any(unit["source_id"] == row["id"]
                             and passage["start"] <= unit["start"] <= unit["end"] <= passage["end"]
                             for unit in reference["units"])
    return {"unique_passages": count, "passages_covering_at_least_one_labeled_unit": supported,
            "characters": chars}

def validate_reference(reference, sources):
    units = set()
    for unit in reference["units"]:
        text = sources[unit["source_id"]]
        if (unit["id"] in units
                or not 0 <= unit["start"] <= unit["qualifier_start"] < unit["qualifier_end"]
                <= unit["end"] <= len(text)):
            raise ValueError("Invalid reference ID or offsets")
        units.add(unit["id"])
    for key in ("scope_contrasts", "direct_contradictions"):
        if any(a == b or a not in units or b not in units for a, b in reference[key]):
            raise ValueError("Invalid reference relation")


def cosine_counts(pairs):
    return {str(level): sum(pair["cosine"] >= level for pair in pairs)
            for level in CONFIG["pair_thresholds"]}



def link_counts(links):
    def source_id(proposal_id):
        return proposal_id.split(":", 1)[1].rsplit(":", 1)[0]

    return {"exact": sum(x["exact"] for x in links),
            "cross_source": sum(source_id(x["ids"][0]) != source_id(x["ids"][1]) for x in links),
            "total": len(links)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("corpus", "reference", "engine", "gliner", "nuextract", "model2vec"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--nuextract-initial", type=Path)
    parser.add_argument("--engine-review", type=Path)
    parser.add_argument("--model2vec-documents", type=Path)
    args = parser.parse_args()
    _, sources = load_corpus(args.corpus)
    reference = read(args.reference)
    validate_reference(reference, sources)
    engine, gliner, nu, similarity = map(read, (args.engine, args.gliner, args.nuextract, args.model2vec))
    excerpts = engine["excerpts"]
    exposure = {unit["id"] for unit in reference["units"]
                if sources[unit["source_id"]][unit["start"]:unit["end"]] in excerpts[unit["source_id"]]}
    expanded = expand_paragraphs(gliner, sources)
    report = {
        "records": len(sources),
        "target_body_characters": sum(map(len, sources.values())),
        "original_records_preserved": engine["records_in_store"],
        "document_pair_count": len(engine["pairs"]),
        "maximum_lexical_document_cosine": max(p["cosine"] for p in engine["pairs"]),
        "maximum_model2vec_document_cosine": max(p["cosine"] for p in similarity["pairs"]),
        "gold_equivalent_document_pair_count": len(reference["document_equivalent_pairs"]),
        "reference_sha256": hashlib.sha256(args.reference.read_bytes()).hexdigest(),
        "corpus_sha256": hashlib.sha256(args.corpus.read_bytes()).hexdigest(),
        "engine_lexical": {"span_exposure": unit_counts(reference, exposure),
                           "dedup_stats": engine["dedup_stats"],
                           "cosine_candidates": cosine_counts(engine["pairs"]),
                           "dedup_eligibility": engine["text_eligible_counts"],
                           "resources": engine["resources"]},
        "gliner": score(reference, sources, [gliner]) | {"resources": gliner["resources"]},
        "nuextract": score(reference, sources, [nu]) | {"resources": nu["resources"], "tokens": nu["tokens"]},
        "union": score(reference, sources, [gliner, nu]),
        "gliner_plus_paragraphs": score(reference, sources, [expanded]) | passage_budget(expanded, reference),
        "model2vec_semhash": {
            "engine_dedup_stats": similarity["engine"]["dedup_stats"],
            "cosine_candidates": cosine_counts(similarity["pairs"]),
            "document_duplicate_link_counts": {k: len(v["links"]) for k, v in similarity["semhash"].items()},
            "combined_claim_items": similarity["combined_claim_items"],
            "combined_claim_links": {
                k: link_counts(v["links"])
                for k, v in similarity["combined_claim_links"].items()
            },
            "resources": similarity["resources"],
        },
    }
    if args.nuextract_initial:
        initial = read(args.nuextract_initial)
        report["nuextract_initial_legacy_parser"] = score(reference, sources, [initial]) | {
            "resources": initial["resources"], "tokens": initial["tokens"]
        }
    if args.engine_review:
        review = read(args.engine_review)
        report["engine_review_same_specialist_backend"] = score(reference, sources, [review]) | {
            "resources": review["resources"], "tokens": review["tokens"],
            "finish_reason": review["finish_reason"],
            "import_error_type": review["import_stats"].get("error"),
            "engine_normalized_quotes_verified": review["import_stats"].get("quotes_verified"),
        }
    if args.model2vec_documents:
        report["model2vec_semhash"]["document_only_resources"] = read(args.model2vec_documents)["resources"]
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
