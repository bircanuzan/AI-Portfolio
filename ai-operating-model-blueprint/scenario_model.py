"""Synthetic operating model prioritization and capacity-value model."""
from dataclasses import dataclass

@dataclass(frozen=True)
class UseCase:
    name: str
    value: int
    feasibility: int
    readiness: int
    risk: int
    consequential: bool

    def score(self):
        values = (self.value, self.feasibility, self.readiness, self.risk)
        if any(not 1 <= x <= 5 for x in values):
            raise ValueError("Ratings must be between 1 and 5")
        return round(.4*self.value + .25*self.feasibility + .2*self.readiness + .15*(6-self.risk), 2)

    def gate(self):
        if self.risk >= 4:
            return "RISK REVIEW REQUIRED"
        if self.consequential:
            return "HUMAN APPROVAL REQUIRED"
        return "CONTROLLED PILOT ELIGIBLE"

def scenario(tasks_per_month, baseline_minutes, assisted_minutes, review_minutes,
             adoption, hourly_cost, monthly_cost):
    if not 0 <= adoption <= 1 or min(tasks_per_month, baseline_minutes, assisted_minutes,
                                     review_minutes, hourly_cost, monthly_cost) < 0:
        raise ValueError("Invalid assumptions")
    hours = tasks_per_month * adoption * (baseline_minutes-assisted_minutes-review_minutes)/60
    return round(hours*12, 2), round((hours*hourly_cost-monthly_cost)*12, 2)

def main():
    cases = [
        UseCase("Policy knowledge retrieval",4,5,4,2,False),
        UseCase("Investor report draft",5,4,4,4,True),
        UseCase("Reconciliation exception triage",5,3,4,3,True),
        UseCase("Due diligence summaries",4,3,3,4,True),
    ]
    for c in sorted(cases,key=lambda c:c.score(),reverse=True):
        print(f"{c.name}: {c.score():.2f} | {c.gate()}")
    for adoption in (.3,.6,.9):
        hours, net = scenario(400,30,12,8,adoption,60,1000)
        print(f"Adoption {adoption:.0%}: annual capacity {hours:.0f} hours; net capacity value USD {net:,.0f}")
    assert cases[1].gate() == "RISK REVIEW REQUIRED"
    assert cases[2].gate() == "HUMAN APPROVAL REQUIRED"
    assert scenario(400,30,12,8,.6,60,1000) == (480.0,16800.0)

if __name__ == "__main__":
    main()
