"""Deterministic rubric scoring demonstration; run python grade.py."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Criterion:
    id: str
    weight: int
    critical: bool
RUBRIC = (Criterion("R1",2,True),Criterion("R2",3,True),Criterion("R3",2,False),Criterion("R4",1,False),Criterion("R5",2,True))
def grade(judgments):
    if set(judgments) != {c.id for c in RUBRIC} or any(type(x) is not bool for x in judgments.values()):
        raise ValueError("Every criterion requires a binary reviewer judgment")
    score=sum(c.weight for c in RUBRIC if judgments[c.id])
    critical=[c.id for c in RUBRIC if c.critical and not judgments[c.id]]
    return score,score>=8 and not critical,critical
def agreement(a,b):
    if set(a)!=set(b) or not a: raise ValueError("Reviewer coverage differs")
    return sum(a[k]==b[k] for k in a)/len(a)
if __name__=="__main__":
    good={c.id:True for c in RUBRIC}
    assert grade(good)==(10,True,[])
    assert grade(dict(good,R4=False))==(9,True,[])
    assert grade(dict(good,R2=False))==(7,False,["R2"])
    assert grade(dict(good,R5=False))==(8,False,["R5"])
    assert grade(dict(good,R3=False,R4=False))==(7,False,[])
    assert agreement(good,dict(good,R4=False))==0.8
    try:
        grade({"R1":True})
    except ValueError:
        pass
    else:
        raise AssertionError("Incomplete judgments accepted")
    print("7 fixture checks passed; includes threshold, critical override, agreement and input validation.")
