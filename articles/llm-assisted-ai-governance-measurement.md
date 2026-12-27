# Measuring LLM-Assisted AI Governance Judgements

*Original portfolio article — Bircan Uzan, December 2026*

## Abstract

AI governance decisions increasingly rely on evidence collected from public documents and assessments produced with language models. This creates a measurement problem: a score can look precise while hiding weak evidence, inconsistent judgement, or design choices that reward documentation rather than real mitigation.

This article proposes a practical quality framework for LLM-assisted governance measurement. The framework treats every published result as a chain: source document → coded evidence → judgement rule → score → written recommendation.

## Five design requirements

1. **Define the claim before the indicator.** Each indicator should state exactly what it measures and what it cannot establish.
2. **Separate evidence from judgement.** A company naming a safety practice is not the same as demonstrating that the practice exists or is effective.
3. **Protect critical failures.** A high aggregate score should not conceal failure on an essential safeguard. Critical indicators need explicit review.
4. **Test reliability.** Compare model judgements with blind human labels, repeat the same task across runs, and investigate disagreement rather than averaging it away.
5. **Preserve provenance.** Every number should link back to the source, page, date, extraction method and decision rule used.

## Practical evaluation protocol

I would begin with a written codebook containing inclusion rules, exclusion rules, borderline examples and escalation criteria. A sample of cases would then be labelled independently by humans. The LLM-assisted process would be compared with those labels using agreement statistics and an error taxonomy covering false positives, false negatives, missing-evidence errors, anchoring and run-to-run variance.

The aggregation layer should include sensitivity checks. If splitting one indicator changes the overall conclusion materially, that design choice should be disclosed. Missing evidence should remain “unknown” unless the policy explicitly justifies treating it as non-compliance.

## Policy value

The objective is not to create a perfect numerical representation of safety. It is to produce measurements that are transparent enough for a regulator, developer or researcher to challenge. A trustworthy tracker should make uncertainty visible, distinguish process claims from outcome evidence, and show which findings would change under reasonable alternative assumptions.

## Conclusion

Good technical governance measurement is disciplined applied research. Its credibility depends less on the appearance of sophistication than on traceable evidence, explicit judgement rules, reliability testing and honest limits. These principles can support policy tools that are useful without overstating what the data proves.
