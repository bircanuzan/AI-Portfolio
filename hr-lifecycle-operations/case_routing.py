"""Synthetic ER&T ticket routing and SLA monitoring; no live Zendesk connection."""
from datetime import datetime, timedelta, timezone
from collections import Counter
import json

def route(case, now):
    priority = "urgent" if case.get("safety_risk") else "high" if case["type"] in {"termination","grievance"} else "normal"
    group = {"termination":"ER Legal","grievance":"ER Specialist","contract_change":"Transitions","offboarding":"Transitions"}.get(case["type"], "Manual triage")
    if not case.get("country") or not case.get("evidence_complete"):
        group = "Manual triage"
    due = datetime.fromisoformat(case["created_at"]) + timedelta(hours={"urgent":4,"high":24,"normal":72}[priority])
    return {"external_id":case["id"],"group":group,"priority":priority,"sla_due_at":due.isoformat(),"sla_breached":now>due,"human_review":True}

def dashboard(rows):
    return {"open_cases":len(rows),"breaches":sum(r["sla_breached"] for r in rows),"by_group":dict(Counter(r["group"] for r in rows))}

if __name__ == "__main__":
    now=datetime(2026,12,17,12,tzinfo=timezone.utc)
    common={"country":"AE","evidence_complete":True,"created_at":"2026-12-16T10:00:00+00:00"}
    cases=[dict(common,id="S01",type="termination"),dict(common,id="S02",type="grievance",safety_risk=True),dict(common,id="S03",type="offboarding"),dict(common,id="S04",type="contract_change",evidence_complete=False)]
    rows=[route(c,now) for c in cases]
    assert rows[0]["group"]=="ER Legal" and rows[0]["sla_breached"]
    assert rows[1]["priority"]=="urgent"
    assert not rows[2]["sla_breached"]
    assert rows[3]["group"]=="Manual triage"
    assert all(r["human_review"] for r in rows)
    assert dashboard(rows)["breaches"]==2
    print(json.dumps({"tickets":rows,"dashboard":dashboard(rows)},indent=2))
