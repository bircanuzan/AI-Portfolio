"""Fail-closed prototype for AI pilot release decisions using synthetic controls."""
import json
from dataclasses import dataclass

BASE = {"C01", "C02", "C03", "C05", "C06"}
IMPACT = {"C04", "C07"}

@dataclass(frozen=True)
class Assessment:
    name: str
    likelihood: int
    impact: int
    consequential: bool
    controls: dict
    independent_approval: bool = False

def evaluate(a):
    if not (1 <= a.likelihood <= 5 and 1 <= a.impact <= 5):
        raise ValueError("Risk ratings must be 1 to 5")
    score = a.likelihood * a.impact
    tier = "HIGH" if score >= 15 else "MEDIUM" if score >= 8 else "LOW"
    required = BASE | (IMPACT if a.consequential else set())
    reasons = []
    for c in sorted(required):
        record = a.controls.get(c, {})
        if (record.get("status") != "PASS" or
                not str(record.get("evidence_id") or "").strip()):
            reasons.append(f"{c}: missing or failed evidence")
    if tier == "HIGH" and not a.independent_approval:
        reasons.append("Independent risk approval missing")
    return {"use_case": a.name, "inherent_risk_score": score, "tier": tier,
            "decision": "BLOCKED" if reasons else "CONTROLLED PILOT ELIGIBLE",
            "reasons": reasons, "required_controls": sorted(required),
            "autonomous_consequential_execution": False}

def synthetic_evidence(ids):
    return {c: {"status": "PASS", "evidence_id": "SYNTHETIC-" + c} for c in ids}

def main():
    cases = [
        Assessment("Internal policy search",2,3,False,synthetic_evidence(BASE)),
        Assessment("Investor communication draft",4,5,True,synthetic_evidence(BASE|IMPACT)),
        Assessment("Reconciliation triage",3,4,True,synthetic_evidence((BASE|IMPACT)-{"C05"})),
        Assessment("External disclosure preparation",4,5,True,synthetic_evidence(BASE|IMPACT),True)
    ]
    results = [evaluate(c) for c in cases]
    print(json.dumps(results, indent=2))
    assert [r["decision"] for r in results] == [
        "CONTROLLED PILOT ELIGIBLE","BLOCKED","BLOCKED","CONTROLLED PILOT ELIGIBLE"]
    assert any("C05" in r for r in results[2]["reasons"])
    assert all(not r["autonomous_consequential_execution"] for r in results)
    empty = evaluate(Assessment("No evidence",1,1,False,{}))
    assert empty["decision"] == "BLOCKED"

if __name__ == "__main__":
    main()
