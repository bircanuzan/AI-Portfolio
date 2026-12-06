"""Illustrative pilot gate and benefits model; no real systems or model calls."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Pilot:
    name: str
    tasks_month: int
    baseline_minutes: float
    assisted_minutes: float
    review_minutes: float
    adoption: float
    hourly_cost: float
    monthly_cost: float
    evidence_ok: bool
    access_ok: bool
    security_ok: bool
    owner_approved: bool

def evaluate(p):
    if min(p.tasks_month,p.baseline_minutes,p.assisted_minutes,p.review_minutes,p.hourly_cost,p.monthly_cost)<0 or not 0<=p.adoption<=1:
        raise ValueError("Invalid scenario")
    hours=p.tasks_month*p.adoption*(p.baseline_minutes-p.assisted_minutes-p.review_minutes)/60*12
    net=hours*p.hourly_cost-12*p.monthly_cost
    gates={"evidence":p.evidence_ok,"access":p.access_ok,"security":p.security_ok,"owner":p.owner_approved}
    failures=[key for key,val in gates.items() if val is not True]
    return {"name":p.name,"annual_capacity_hours":round(hours,2),"net_capacity_value":round(net,2),"failed_gates":failures,"decision":"CONTROLLED PILOT REVIEW" if not failures and net>0 else "HOLD","autonomous_action":False}

if __name__=="__main__":
    cases=[
        Pilot("Operations exception triage",1200,20,8,4,.6,35,1000,True,True,True,True),
        Pilot("R&D knowledge search",700,30,12,6,.5,40,500,True,False,True,True),
        Pilot("CRM briefing draft",500,15,7,4,.5,35,700,True,True,True,True),
    ]
    results=[evaluate(p) for p in cases]
    for result in results: print(result)
    assert results[0]["annual_capacity_hours"]==1152
    assert results[0]["decision"]=="CONTROLLED PILOT REVIEW"
    assert results[1]["failed_gates"]==["access"]
    assert results[2]["decision"]=="HOLD"
    assert all(not r["autonomous_action"] for r in results)
