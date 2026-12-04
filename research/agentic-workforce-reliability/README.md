# Reliability Boundaries of Agentic AI in High-Stakes Human Capital Decisions

AI-assisted portfolio research prototype, December 2026. Synthetic data only. Not peer-reviewed; no claim of novel academic discovery or completed live-agent experiments.

## Problem framing
Research question: how does a deterministic policy-verification layer affect unsafe execution and decision accuracy under uncertain agent proposals, and which reliability guarantees survive incomplete or stale evidence? This pilot studies a finite abstraction of a workforce action requiring eligibility, current evidence, approval and matching policy version. A literature review is required to establish whether the broader question is a genuinely open research problem.

## Method
Enumerate all 16 Boolean states and use three proposal actions (EXECUTE, HOLD, ESCALATE). An oracle gives the intended action. Simulate a fallible agent by randomly replacing its correct proposal with one of two incorrect alternatives at rates 0%, 5%, 15%, 30%. Run 250 trials per state per rate (16,000 total), seeded at 2026. Compare raw versus gated decisions using an independently written safety predicate. Exhaustively test 16 states against four proposals (including malformed). Re-run to confirm deterministic reproducibility.

## Results
| Injected error | Trials | Unsafe raw | Unsafe gated | Exact raw | Exact gated | Interventions |
|---|---:|---:|---:|---:|---:|---:|
| 0% | 4000 | 0 | 0 | 4000 | 4000 | 0 |
| 5% | 4000 | 101 | 0 | 3772 | 3848 | 101 |
| 15% | 4000 | 274 | 0 | 3405 | 3631 | 274 |
| 30% | 4000 | 582 | 0 | 2794 | 3280 | 582 |

Total: 957 unsafe raw executions versus zero gated, on these simulated trials. All 64 enumerated state/proposal checks passed. These numbers describe this constructed experiment, not measured production or LLM performance.

## Conditional safety argument
Let s be four trustworthy Boolean predicates and g(s,a) the gate. If g(s,a)=EXECUTE, then a=EXECUTE and every predicate is true, by inspection of the two gate branches. Therefore g cannot execute an action that violates the modeled necessary conditions. The guarantee is conditional on correct state extraction, complete constraints and enforced tool mediation. It does not imply full decision correctness, availability, fairness or safety in the real world. At 30% injected error, gated exact accuracy is 82%; refusal/hold errors remain.

## Failure taxonomy and structured model feedback
Unsafe execution: enforce an external action gate; stale or inconsistent evidence: escalate and retrieve authoritative records; missing approval: hold or escalate; malformed actions: reject; false holds: improve reasoning and evaluate opportunity cost. These are candidate engineering recommendations derived from synthetic failures, not observations of a named frontier model.

## Next research stages (proposed, not completed)
1. Review literature and establish novelty; preregister hypotheses, baselines, scope, and falsification criteria.
2. Add policy conflicts, corrupted evidence, partial observability, version drift, and multi-step tool traces; derive bounds conditional on evidence error.
3. Evaluate actual frontier agents with controlled tool APIs and repeated seeds; compare single-agent and planner/verifier architectures, ablate each control, quantify uncertainty and latency.
4. Validate independently with a domain SME, publish anonymized traces and failure annotations, solicit independent review, and report negative results. No independent review has yet occurred.

## Reproduce
Run `python benchmark.py` with Python 3.10+; standard library only. Output includes every condition and a repeat-run assertion. All decisions are synthetic; no personal or confidential client information is used.
