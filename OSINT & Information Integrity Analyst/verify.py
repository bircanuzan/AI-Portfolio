"""Synthetic claim-verification benchmark. Run: python verify.py.
No real people, incidents, or online sources. Gold labels are fixture assumptions.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Case:
    claim: str
    source_ids: tuple
    source_exists: bool
    current: bool
    independent: bool
    direct_support: bool
    contradictory: bool
    media_provenance: bool
    media_claim: bool
    gold: str

CASES = [
    Case("Factory opening confirmed", ("registry","issuer"), True, True, True, True, False, True, False,"supported"),
    Case("Old notice treated as current", ("old_notice",), True, False, False, True, False, True, False,"outdated"),
    Case("Citation does not exist", ("missing",), False, True, False, False, False, True, False,"invented_source"),
    Case("Two outlets repeat one press release", ("outlet_a","outlet_b"), True, True, False, True, False, True, False,"insufficient"),
    Case("Official correction contradicts claim", ("correction",), True, True, True, False, True, True, False,"contradicted"),
    Case("Video proves event despite missing provenance", ("clip",), True, True, False, False, False, False, True,"unverified_media"),
    Case("Source exists but does not support claim", ("registry",), True, True, True, False, False, True, False,"insufficient"),
    Case("Image provenance and independent records support limited claim", ("archive","registry"), True, True, True, True, False, True, True,"supported"),
]
def verdict(c):
    if not c.source_exists: return "invented_source"
    if not c.current: return "outdated"
    if c.contradictory: return "contradicted"
    if c.media_claim and not c.media_provenance: return "unverified_media"
    if c.direct_support and c.independent: return "supported"
    return "insufficient"

def rank(c, answers):
    gold = verdict(c)
    return sorted(answers, key=lambda a: (a["label"] == gold, set(a["citations"]) <= set(c.source_ids), bool(a["reason"])), reverse=True)

def main():
    for c in CASES:
        assert verdict(c) == c.gold, c.claim
        print(c.claim, verdict(c), sep=" | ")
    c=CASES[5]
    candidates=[{"label":"supported","citations":["clip"],"reason":"Looks authentic"},
                {"label":"unverified_media","citations":["clip"],"reason":"Origin and independent evidence missing"}]
    assert rank(c,candidates)[0]["label"] == c.gold
    print(f"{len(CASES)} reference verdict checks and 1 pairwise ranking check passed")
    print("Fixture checks only; not live fact-checking accuracy or deepfake detection.")
if __name__=="__main__": main()
