"""Termeni-ancora ai unei cercetari: cuvintele de continut din subiect (si, separat, din
obiectiv). Folositi ca al doilea semnal, independent de embeddings, la filtrarea "doar gunoi":
o sursa e respinsa local doar daca NU contine termenii subiectului SI semantica ei e la nivelul
de fond. Potrivire pe radacina (primele 5 litere), ca sa prinda plural/derivate."""
from __future__ import annotations

from .util import keywords, tokens

STEM = 5
# cuvinte prea generale ca sa ancoreze singure un subiect
GENERIC = set("""effect effects impact impacts health performance benefit benefits study studies
research review analysis evidence outcome outcomes use using based data effectiveness
risk risks factor factors""".split())


def _stem(t: str) -> str:
    return t[:STEM]


class Anchors:
    def __init__(self, topic: str, objective: str = "", extra: list[str] | None = None):
        def stems(text):
            return list(dict.fromkeys(_stem(t) for t in keywords(text) if t not in GENERIC))
        self.topic = stems(topic) or list(dict.fromkeys(_stem(t) for t in keywords(topic)))
        self.objective = [s for s in stems(objective) if s not in self.topic]
        self.extra = [s for e in (extra or []) for s in stems(e)
                      if s not in self.topic and s not in self.objective]

    def score(self, text: str) -> dict:
        have = {_stem(t) for t in tokens(text) if len(t) >= 3}
        t_hit = sum(1 for s in self.topic if s in have)
        o_hit = sum(1 for s in self.objective if s in have)
        return {"topic_frac": t_hit / max(1, len(self.topic)), "topic_hits": t_hit,
                "obj_hits": o_hit, "extra_hits": sum(1 for s in self.extra if s in have)}

    def anchored(self, text: str, min_topic_frac: float, min_obj_hits: int = 2) -> bool:
        """Contine destui termeni ai subiectului (sau, alternativ, mai multi termeni ai
        obiectivului) ca sa nu poata fi declarata gunoi fara o evaluare mai atenta."""
        s = self.score(text)
        return s["topic_frac"] >= min_topic_frac or s["obj_hits"] >= min_obj_hits
