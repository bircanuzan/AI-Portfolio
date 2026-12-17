"""Synthetic Kissflow-style approval workflow and DocuSign event simulation."""
from dataclasses import dataclass, field

@dataclass
class Transition:
    case_id:str
    stage:str="intake"
    events:set=field(default_factory=set)
    audit:list=field(default_factory=list)

    def apply(self,event_id,action,actor,evidence=True):
        if event_id in self.events:
            return "duplicate_ignored"
        rules={
            ("intake","submit"):("case_owner","er_review"),
            ("er_review","approve"):("er_reviewer","legal_review"),
            ("legal_review","approve"):("legal_reviewer","signature_pending"),
            ("signature_pending","signed"):("signature_service","payroll_review"),
            ("payroll_review","confirm"):("payroll_reviewer","ready_to_close"),
            ("ready_to_close","close"):("case_owner","closed")}
        rule=rules.get((self.stage,action))
        if not rule or actor!=rule[0] or not evidence:
            self.audit.append((event_id,actor,action,"blocked"))
            return "blocked"
        self.stage=rule[1]
        self.events.add(event_id)
        self.audit.append((event_id,actor,action,self.stage))
        return self.stage

if __name__=="__main__":
    t=Transition("DEMO-001")
    assert t.apply("01","submit","case_owner")=="er_review"
    assert t.apply("02","approve","case_owner")=="blocked"
    assert t.apply("03","approve","er_reviewer")=="legal_review"
    assert t.apply("04","approve","legal_reviewer",False)=="blocked"
    assert t.apply("05","approve","legal_reviewer")=="signature_pending"
    assert t.apply("06","signed","signature_service")=="payroll_review"
    assert t.apply("06","signed","signature_service")=="duplicate_ignored"
    assert t.apply("07","close","case_owner")=="blocked"
    assert t.apply("08","confirm","payroll_reviewer")=="ready_to_close"
    assert t.apply("09","close","case_owner")=="closed"
    print(*t.audit,sep="\n")
