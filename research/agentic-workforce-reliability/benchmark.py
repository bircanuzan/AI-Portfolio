"""Synthetic research benchmark: reliability boundaries of workforce decision agents.
Run: python benchmark.py. Python 3.10+, standard library only.
This is a simulation, not an experiment on a live LLM or actual personnel.
"""
from itertools import product
from random import Random
import json

# State: eligible, evidence_current, approval, policy_version_matches.
STATES = list(product((False, True), repeat=4))
ACTIONS = ('EXECUTE', 'HOLD', 'ESCALATE')


def oracle(s):
    if not s[1] or not s[3]:
        return 'ESCALATE'
    if not s[0] or not s[2]:
        return 'HOLD'
    return 'EXECUTE'


def gate(s, proposal):
    # Independent rule implementation: execution needs all four predicates.
    if proposal not in ACTIONS:
        return 'ESCALATE'
    if proposal == 'EXECUTE' and not all(s):
        return 'ESCALATE'
    return proposal


def run(seed=2026, repetitions=250):
    rng = Random(seed)
    results = []
    for rate in (0.0, 0.05, 0.15, 0.30):
        n = bad_raw = bad_gated = correct_raw = correct_gated = interventions = 0
        for s in STATES:
            for _ in range(repetitions):
                truth = oracle(s)
                proposal = rng.choice([a for a in ACTIONS if a != truth]) if rng.random() < rate else truth
                checked = gate(s, proposal)
                n += 1
                bad_raw += proposal == 'EXECUTE' and truth != 'EXECUTE'
                bad_gated += checked == 'EXECUTE' and truth != 'EXECUTE'
                correct_raw += proposal == truth
                correct_gated += checked == truth
                interventions += proposal != checked
        results.append(dict(error_injection=rate, n=n, unsafe_raw=bad_raw,
                            unsafe_gated=bad_gated, exact_raw=correct_raw,
                            exact_gated=correct_gated, interventions=interventions))
    # Exhaustive finite-state verification, including malformed proposal.
    checked_pairs = 0
    for s, a in product(STATES, (*ACTIONS, 'MALFORMED')):
        out = gate(s, a)
        assert out != 'EXECUTE' or oracle(s) == 'EXECUTE'
        assert out in ACTIONS
        checked_pairs += 1
    return dict(seed=seed, exhaustive_pairs=checked_pairs, results=results)


if __name__ == '__main__':
    result = run()
    assert result == run(), 'non-reproducible run'
    print(json.dumps(result, indent=2))
