# Computational Verification of Multi-Agent Decision Systems Under Uncertainty

**Independent AI-assisted technical research report | 4 December 2026 | Version 1.0**

## Abstract
Agreement between agents is not necessarily evidence of correctness. This study quantifies binary decision reliability under independent errors and a common-mode failure mechanism. Exact rational arithmetic verifies closed-form expressions against exhaustive enumeration. The model demonstrates a safety–availability trade-off and a common-mode error floor. This is synthetic mathematical analysis, not a peer-reviewed publication or empirical frontier-model evaluation.

## Research question and hypotheses
When does redundant voting reduce error, and when does agreement conceal a shared error? Hypotheses: majority voting improves over single-agent decisions for independent error probability below 0.5; requiring unanimity lowers unconditional wrong acceptance but increases abstention; a common-mode error cannot be eliminated by voting alone.

## Model and derivation
Truth T is uniform binary. With probability c, a shared shock forces all three agents to return the wrong answer; otherwise each agent independently flips T with probability e. This is an intentionally simplified common-mode model, not a fitted model of agent correlations.

Single error: c + (1-c)e.
Majority error: c + (1-c)[3e²(1-e)+e³] = c + (1-c)(3e²-2e³).
Unanimity policy accepts only matching votes; unconditional wrong acceptance: c + (1-c)e³.
Abstention: (1-c)3e(1-e).
Conditional wrong acceptance among accepted decisions equals unconditional wrong acceptance divided by 1 minus abstention.

The single-minus-majority error difference is (1-c)e(1-e)(1-2e), positive for 0<e<0.5 and c<1. Since all agents are wrong during a shock, neither voting rule can reduce unconditional wrong acceptance below c in this model. These are conditional mathematical properties, not novel general theorems about AI agents.

## Experimental protocol
Enumerate truth, shock and all eight independent error vectors (32 weighted states per condition). Use fractions.Fraction for exact calculations, not Monte Carlo approximations. Test nine combinations of e and c and assert four closed-form identities for each. All 36 assertions pass.

## Results
| e | c | Single error % | Majority error % | Unanimous wrong acceptance % | Abstention % |
|---:|---:|---:|---:|---:|---:|
| .05 | 0 | 5 | .725 | .0125 | 14.25 |
| .05 | .10 | 14.5 | 10.6525 | 10.01125 | 12.825 |
| .05 | .25 | 28.75 | 25.54375 | 25.009375 | 10.6875 |
| .15 | 0 | 15 | 6.075 | .3375 | 38.25 |
| .15 | .10 | 23.5 | 15.4675 | 10.30375 | 34.425 |
| .15 | .25 | 36.25 | 29.55625 | 25.253125 | 28.6875 |
| .30 | 0 | 30 | 21.6 | 2.7 | 63 |
| .30 | .10 | 37 | 29.44 | 12.43 | 56.7 |
| .30 | .25 | 47.5 | 41.2 | 27.025 | 47.25 |

At e=.15, increasing c from zero to .10 raises unanimous wrong acceptance from .3375% to 10.30375%, despite lower abstention. This highlights why consensus alone is inadequate. The wrong acceptance metric uses all trials as denominator; do not compare it with conditional error among accepted decisions without adjusting for coverage.

## Implications and next research
For high-stakes enterprise decisions, test independently sourced evidence, diverse verification mechanisms, policy checks and escalation rather than assuming repeated model agreement is independent. An empirical extension would estimate joint error patterns on held-out benchmark tasks, compare different models and tools, and report uncertainty, calibration, coverage and cost. No real agents, production systems or personal data were used. Literature review and external peer review remain necessary.

## Reproducibility
Run `python verification.py` (Python 3.10+, standard library). The output contains all nine conditions. Exact rational assertions are executed before conversion to floats for reporting. AI-assisted implementation and report; independent human review has not been performed.
