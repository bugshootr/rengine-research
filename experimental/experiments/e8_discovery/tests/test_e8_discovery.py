import json, sqlite3, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from match import classify, reddit_id, youtube_id  # noqa: E402

GOLD = HERE.parent.parent.parent / "research" / "benchmarks" / "e8" / "music-production-gold-v1.json"


class MatchRules(unittest.TestCase):
    def test_scheme_www_trailing_slash_tracking(self):
        al = ["learningmusic.ableton.com/"]
        for u in ("http://learningmusic.ableton.com", "https://www.learningmusic.ableton.com/?utm_source=x#top"):
            self.assertEqual(classify(u, al), "strict")

    def test_no_substring_matches(self):
        al = ["musictheory.net/lessons"]
        self.assertIsNone(classify("https://musictheory.net.evil.example/lessons", al))
        self.assertIsNone(classify("https://musictheory.net/lessonsextra", al))
        self.assertIsNone(classify("https://example.com/?u=musictheory.net/lessons", al))

    def test_child_is_candidate_only(self):
        self.assertEqual(classify("https://learningmusic.ableton.com/notes-and-scales/x", ["learningmusic.ableton.com/"]), "child")
        self.assertEqual(classify("https://www.soundonsound.com/techniques/mixing-essentials/part2", ["soundonsound.com/techniques/mixing-essentials"]), "child")
        self.assertIsNone(classify("https://www.soundonsound.com/techniques/other", ["soundonsound.com/techniques/mixing-essentials"]))

    def test_youtube_ids_case_sensitive(self):
        al = ["youtube:rgaTLrZGlk0"]
        for u in ("https://www.youtube.com/watch?v=rgaTLrZGlk0&t=30s", "https://youtu.be/rgaTLrZGlk0?si=abc",
                  "https://www.youtube.com/embed/rgaTLrZGlk0", "https://www.youtube.com/shorts/rgaTLrZGlk0"):
            self.assertEqual(classify(u, al), "strict", u)
        self.assertIsNone(classify("https://www.youtube.com/watch?v=rgatlrzglk0", al))
        self.assertIsNone(classify("https://www.youtube.com/@AndrewHuang", al))
        self.assertIsNone(youtube_id("https://example.com/watch?v=rgaTLrZGlk0"))

    def test_reddit_post_id(self):
        al = ["reddit:1wqp89y"]
        self.assertEqual(classify("https://old.reddit.com/r/Learnmusicproduction/comments/1wqp89y/how_did_you/", al), "strict")
        self.assertIsNone(classify("https://www.reddit.com/r/Learnmusicproduction/comments/other1/x/", al))
        self.assertEqual(reddit_id("https://redd.it/abc123"), "abc123")

    def test_semantic_query_kept(self):
        al = ["open.edu/openlearn/mod/oucontent/view.php?id=1791"]
        self.assertEqual(classify("https://www.open.edu/openlearn/mod/oucontent/view.php?id=1791&utm=1", al), "strict")
        self.assertIsNone(classify("https://www.open.edu/openlearn/mod/oucontent/view.php?id=9999", al))


def make_db(path, rows):
    c = sqlite3.connect(path)
    c.executescript("""
    CREATE TABLE sources(id INTEGER PRIMARY KEY, url TEXT);
    CREATE TABLE raw_results(run_id INT, source_id INT, query_id INT);
    CREATE TABLE run_sources(run_id INT, source_id INT);
    CREATE TABLE selection(run_id INT, source_id INT, below_threshold INT);
    CREATE TABLE screening(run_id INT, source_id INT, stage TEXT);
    CREATE TABLE claims(run_id INT, source_id INT, quote_verified INT);
    CREATE TABLE documents(source_id INT, method TEXT, final_url TEXT);
    CREATE TABLE queries(run_id INT, provider TEXT, text TEXT, status TEXT, purpose TEXT, iteration INT, error TEXT, blocked TEXT);
    """)
    for i, (url, stages) in enumerate(rows, 1):
        c.execute("INSERT INTO sources VALUES (?,?)", (i, url))
        c.execute("INSERT INTO raw_results VALUES (1,?,1)", (i,))
        c.execute("INSERT INTO run_sources VALUES (1,?)", (i,))
        if "retained" in stages: c.execute("INSERT INTO selection VALUES (1,?,0)", (i,))
        if "reviewed" in stages: c.execute("INSERT INTO screening VALUES (1,?,'llm')", (i,))
        if "cited" in stages: c.execute("INSERT INTO claims VALUES (1,?,1)", (i,))
        if "full" in stages: c.execute("INSERT INTO documents VALUES (?,?,NULL)", (i, "trafilatura"))
        else: c.execute("INSERT INTO documents VALUES (?,?,NULL)", (i, "snippet"))
    c.execute("INSERT INTO queries VALUES (1,'searxng','best free mixing tutorials','done','plan',1,'','')")
    c.execute("INSERT INTO queries VALUES (1,'searxng','cambridge-mt multitrack library','done','plan',1,'','')")
    c.commit(); c.close()


class EndToEnd(unittest.TestCase):
    def test_scoring_and_leak_flag(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, out = Path(d) / "a.db", Path(d) / "b.db", Path(d) / "out"
            make_db(a, [("https://www.cambridge-mt.com/ms3/mtk/", ["retained", "reviewed", "cited", "full"]),
                        ("https://www.soundonsound.com/techniques/mixing-essentials", ["retained"]),
                        ("https://www.soundonsound.com/techniques/mixing-essentials/extra", []),
                        ("https://example.com/unrelated", ["retained"]),
                        ("https://learningmusic.ableton.com/", [])])   # a theory item seen in a mixing run
            make_db(b, [("https://www.youtube.com/watch?v=yRzMby4PXzc", ["retained"])])
            subprocess.run([sys.executable, "-I", str(HERE / "score_discovery.py"), "--gold", str(GOLD),
                            "--arm", f"A:{a}:1:mixing", "--arm", f"B:{b}:1:mixing", "--out", str(out)], check=True)
            r = json.load(open(out / "e8_discovery_scores.json"))
            A = r["arms"]["A"]["mixing"]
            self.assertEqual(A["n_edu"], 12)
            self.assertEqual(A["strict"], {"discovered": 2, "retained": 2, "reviewed": 1, "cited": 1, "full_text": 1})
            self.assertEqual(A["found"]["M01"]["strict"]["cited"], "https://www.cambridge-mt.com/ms3/mtk/")
            self.assertEqual([x["ref"] for x in A["off_topic_hits"]], ["T01"])        # not counted
            self.assertEqual(r["arms"]["B"]["mixing"]["strict"]["discovered"], 1)
            self.assertEqual(r["paired"]["discordant_items"]["only_A"], ["M01", "M03"])
            self.assertEqual(r["paired"]["discordant_items"]["only_B"], ["M09"])
            self.assertIn("exact path match only", "exact path match only")
            self.assertIn("/extra", (out / "child_candidates.csv").read_text())       # child not counted
            self.assertIn("cambridge-mt", (out / "leakage_flags.csv").read_text())    # leaked query flagged
            self.assertEqual(r["gold_sha256"], __import__("hashlib").sha256(GOLD.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
