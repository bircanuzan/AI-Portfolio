"""Illustrative AI investment prioritization. No live services or client data."""
from dataclasses import dataclass
import json

@dataclass(frozen=True)
class UseCase:
    name: str
    benefit: int
    feasibility: int
    alignment: int
    urgency: int
    residual_risk: int
    volume: int
    minutes_saved: float
    hourly_cost: float
    adoption: float
    annual_run_cost: float
    upfront_cost: float

def assess(case, readiness, controls_verified):
    scores = (case.benefit, case.feasibility, case.alignment, case.urgency, case.residual_risk)
    if not all(1 <= x <= 5 for x in scores):
        raise ValueError("Scores must be between 1 and 5")
    if len(readiness) != 6 or not all(1 <= x <= 5 for x in readiness):
        raise ValueError("Provide six maturity scores in range 1–5")
    if not 0 <= case.adoption <= 1 or min(case.volume, case.minutes_saved, case.hourly_cost, case.annual_run_cost, case.upfront_cost) < 0:
        raise ValueError("Invalid financial input")
    score = sum(x*w for x,w in zip(scores[:4], (.35,.25,.25,.15)))
    maturity = sum(readiness)/6
    gross = case.volume * case.minutes_saved/60 * case.hourly_cost * case.adoption
    costs = case.upfront_cost + case.annual_run_cost
    net = gross - costs
    decision = ("BLOCK: risk/control review" if case.residual_risk >= 4 or not controls_verified
                else "DEFER: readiness remediation" if maturity < 3
                else "REVIEW: weak value case" if net <= 0
                else "CANDIDATE: human-approved pilot")
    return dict(name=case.name, priority=round(score,2), maturity=round(maturity,2),
                annual_gross_benefit_aed=round(gross,2), first_year_net_aed=round(net,2),
                first_year_roi_pct=round(net/costs*100,2) if costs else None,
                decision=decision)

CASES = [
    UseCase("Policy knowledge assistant",5,4,5,4,2,48000,8,100,.75,45000,60000),
    UseCase("Invoice exception triage",4,4,4,3,2,24000,10,90,.8,25000,40000),
    UseCase("Autonomous candidate rejection",4,3,3,2,5,18000,6,80,.7,20000,30000),
]
if __name__ == "__main__":
    maturity = [4,3,3,3,3,4]
    print(json.dumps(sorted([assess(c,maturity,True) for c in CASES],
                            key=lambda x: -x["priority"]), indent=2))
