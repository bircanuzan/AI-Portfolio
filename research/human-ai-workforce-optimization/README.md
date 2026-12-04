# Algorithmic Optimization of Human–AI Workforce Allocation Under Enterprise Constraints

**Independent AI-assisted technical research report | 4 December 2026 | Version 1.0**

## Abstract
This study formulates task-mode assignment as a two-resource multiple-choice optimization problem with risk restrictions. An exact dynamic-programming solver is validated against exhaustive enumeration and compared with a transparent greedy heuristic on 40 seeded synthetic instances. It demonstrates exact optimality for the modeled objective and constraints, not measured workforce productivity.

## Problem framing
How can an enterprise assign tasks to human-only, human–AI collaborative, AI-only or deferred modes while respecting scarce human hours, AI budget and prohibited autonomous execution for high-risk tasks? The hypothesis is that exact global optimization can outperform locally attractive greedy choices when resources are shared.

## Mathematical formulation
For task i and admissible mode j, define binary x(i,j), utility u(i,j), integer human hours h(i,j), and integer AI cost a(i,j). Maximize sum u(i,j)x(i,j), subject to exactly one mode per task, total human hours <= H, total AI cost <= A, and exclusion of AI-only mode for high-risk tasks. Deferred mode costs zero and returns zero utility, ensuring feasibility. Utilities are synthetic assumptions rather than validated human performance measures.

Dynamic programming: V(i,h,a) = max over feasible modes j of [u(i,j)+V(i+1,h-h(i,j),a-a(i,j))], with V(n,h,a)=0. Every feasible solution begins with one admissible mode and leaves an independent suffix problem with reduced resources. Induction on remaining tasks establishes optimality. The state count is O(nHA), with O(m) candidate modes per state; the value recurrence has O(nHAm) time and O(nHA) value storage (the implementation also stores decision tuples, adding overhead). This is pseudo-polynomial for integer capacities.

## Experimental design
Seed Python Random with 2026. Generate 40 instances of seven tasks. Base utility uniform integer 6–30, human-only hours 2–5, AI cost 1–4, high-risk probability .4. Collaborative mode uses one human hour (two for high risk), AI cost a, utility v-1; low-risk AI-only mode uses zero human hours, AI cost a and utility v-3. Human-only utility v. Resource budgets H=5–12 and A=3–10. Baseline: rank admissible non-deferred modes by utility/(1+human hours+AI cost), assign greedily when both budgets permit, with at most one mode per task. This is one illustrative baseline, not a claim against all heuristics.

## Verification and results
Exhaustive oracle evaluates all 4^7 possible mode vectors for each instance and discards prohibited or over-budget vectors. Assert that the reconstructed DP assignment is feasible, matches the oracle value, and is no worse than the greedy solution. Repeat the seeded run and assert identical output.

| Metric | Observed |
|---|---:|
| Instances | 40 |
| DP / oracle matches | 40/40 |
| Candidate vectors enumerated | 655,360 |
| Aggregate optimal utility | 3,961 |
| Aggregate greedy utility | 3,804 |
| Instances with strict improvement | 32/40 |
| Largest per-instance utility gap | 24 |

Aggregate utility improvement = (3961-3804)/3804 = 4.13%. This is a ratio of synthetic utility sums, not a productivity improvement or financial ROI.

## Limitations and research extension
Small instances enable exact enumeration but do not establish enterprise-scale performance. The model omits task dependencies, uncertain durations, worker preferences, skill matching, fairness, variable AI quality, stochastic outcomes and actual legal/policy requirements. Future studies should test sensitivity to utility and cost estimates, compare mixed-integer programming and stronger heuristics, add robust optimization and human approval workflows, and validate with representative organizational data. No actual employee assignment was made; no peer review or external validation is claimed.

## Reproducibility
Run `python allocation.py` using Python 3.10+ and the standard library. The script emits each instance's budgets, optimum, baseline and gap, plus aggregate metrics, and checks repeat-run equality. AI-assisted implementation and report; independent human review has not been performed.
