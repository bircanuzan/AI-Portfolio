# Computational verification — bounded subset-sum case study

Independent AI-assisted portfolio demonstration, not commissioned research, a peer-reviewed publication, an academic award or an advancement on an open problem.

## Simulated research requirement
Investigate whether a proposed dynamic-programming reachability algorithm matches an independent brute-force oracle for small nonnegative integer arrays. This is a known problem used to demonstrate reproducibility and counterexample detection, not a novel research claim.

## Methodology and solution
State the invariant: after processing the first k items, the reachable set contains exactly the sums obtainable by subsets of those k items. Base case: the empty prefix has reachable set {0}. Inductive step: every subset either excludes the next item (old set) or includes it (old set shifted by that item's value). Use an independent combinatorial oracle to check the implementation on bounded cases; finite tests are not a proof for all inputs. Report discrepancies and assumptions for expert review.

## Reproduce
Python 3 standard library only:
```python
from itertools import product, combinations
n = 0
for size in range(1, 6):
    for arr in product(range(4), repeat=size):
        reachable = {0}
        for x in arr:
            reachable |= {v+x for v in reachable}
        for target in range(sum(arr)+2):
            oracle = any(
                sum(arr[i] for i in ids) == target
                for k in range(size+1)
                for ids in combinations(range(size), k)
            )
            assert (target in reachable) == oracle, (arr, target)
            n += 1
print(n)
```

## Result
The equivalent script was executed in Python: 12,286 bounded array/target comparisons matched the independent oracle with no assertion failures. This does not establish a novel theorem, universal correctness by experiment, or research-level expertise. No actual AI agent performance was measured.

## Technology and skills
Python, exhaustive enumeration, dynamic programming, independent oracle, invariant reasoning, reproducible computation, counterexample testing, structured documentation and AI-assisted research workflow design. In a future agent evaluation, record model/version, proposed solution, verification evidence, failure category and corrective feedback; have a qualified researcher validate the findings.
