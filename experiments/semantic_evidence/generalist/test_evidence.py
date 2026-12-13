import http.server
import json
import tempfile
import threading
import unittest
from pathlib import Path

from evidence import PLAN, Loopback, load_corpus, normalize, operational_counts, request_body
from pilot import MODEL_ALIAS, run


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.source = {"id": "test", "text": "No delay. Ana said it might take longer. No delay."}
        self.claim = {"proposition": "Ana anticipated a possible delay", "quote": "Ana said it might take longer.",
                      "attribution": "third_party", "stance": "uncertain", "qualifiers": ["might"]}

    def response(self, claims, reason="stop"):
        return normalize(self.source, "single", json.dumps({"claims": claims}), reason)

    def test_exact_quote_and_attribution_are_separate(self):
        claim = self.response([self.claim])["claims"][0]
        self.assertEqual(claim["span_status"], "exact")
        lo, hi = claim["candidate_spans"][0]
        self.assertEqual(self.source["text"][lo:hi], claim["quote"])
        self.assertEqual(claim["attribution"], "third_party")

    def test_repeated_and_unmatched_quotes_do_not_become_verified(self):
        repeated = self.claim | {"quote": "No delay."}
        unmatched = self.claim | {"quote": "no delay."}
        rows = [self.response([repeated, unmatched])]
        self.assertEqual(operational_counts(rows)["span_status"], {"ambiguous": 1, "unmatched": 1})
        self.assertEqual(len(rows[0]["claims"][0]["candidate_spans"]), 2)

    def test_invalid_is_distinct_from_empty(self):
        self.assertEqual(self.response([])["state"], "empty")
        self.assertEqual(self.response([], "length")["state"], "failed")
        self.assertEqual(self.response([self.claim | {"stance": "invalid"}])["state"], "failed")
        self.assertEqual(normalize(self.source, "single", "broken", "stop")["state"], "failed")

    def test_frozen_budget_and_whole_body(self):
        one = request_body("objective", self.source["text"], "fixture", "single", "single")
        two = [request_body("objective", self.source["text"], "fixture", "dual", p)
               for p in ("primary", "counterexamples")]
        self.assertEqual(one["max_tokens"], sum(r["max_tokens"] for r in two))
        self.assertEqual(one["max_tokens"], 768)
        for body in [one, *two]:
            self.assertEqual(json.loads(body["messages"][1]["content"])["source_body"], self.source["text"])
            self.assertEqual(body["model"], "fixture")

    def test_hash_and_id_validation(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sources.json"
            p.write_text(json.dumps({"objective": "x", "sources": [self.source, self.source]}))
            with self.assertRaises(ValueError):
                load_corpus(p)
            p.write_text(json.dumps({"objective": "x", "sources": [self.source | {"text_sha256": "bad"}]}))
            with self.assertRaises(ValueError):
                load_corpus(p)

    def test_direct_adapter_uses_one_authenticated_loopback_call(self):
        captured = []
        raw = json.dumps({"claims": [self.claim]})

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                captured.append((self.path, self.headers["Authorization"],
                                 json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
                body = json.dumps({"choices": [{"message": {"content": raw}, "finish_reason": "stop"}],
                                   "usage": {"prompt_tokens": 68, "completion_tokens": 31}}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *_):
                pass

        with http.server.HTTPServer(("127.0.0.1", 0), Handler) as server:
            worker = threading.Thread(target=server.handle_request)
            worker.start()
            req = request_body("fixture", self.source["text"], "fixture", "single", "single")
            reply = Loopback(server.server_port, "fixture-token").complete(req)
            worker.join(timeout=3)
        self.assertEqual(captured, [("/v1/chat/completions", "Bearer fixture-token", req)])
        self.assertEqual(reply["choices"][0]["message"]["content"], raw)


    def test_pilot_counts_unsupported_bodies_and_saves_replies(self):
        requests = [(self.source, "dual", pass_name,
                     request_body("fixture", self.source["text"], MODEL_ALIAS, "dual", pass_name))
                    for pass_name in ("primary", "counterexamples")]
        raw = json.dumps({"claims": [self.claim]})

        class Fake:
            generation_calls = 0

            def call(self, endpoint, body):
                if endpoint == "/v1/models":
                    return {"data": [{"id": MODEL_ALIAS}]}
                if endpoint == "/apply-template":
                    return {"prompt": body["messages"][-1]["content"]}
                if endpoint == "/tokenize":
                    over = "Look independently" in body["content"]
                    return {"tokens": [0] * (PLAN["backend"]["max_prompt_tokens"] + 1 if over else 100)}
                raise AssertionError(endpoint)

            def complete(self, _):
                self.generation_calls += 1
                return {"choices": [{"message": {"content": raw}, "finish_reason": "stop"}],
                        "usage": {"prompt_tokens": 100, "completion_tokens": 70}}

        fake = Fake()
        with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as out:
            rows = list(run(fake, requests, out))
            out.seek(0)
            self.assertEqual([json.loads(line) for line in out], rows)
        self.assertEqual(fake.generation_calls, 1)
        self.assertEqual([r["state"] for r in rows], ["succeeded", "unsupported"])
        self.assertEqual(rows[0]["raw_reply"], raw)


if __name__ == "__main__":
    unittest.main()
