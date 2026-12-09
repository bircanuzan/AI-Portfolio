"""Synthetic metadata quality checks for a smartphone photo collection.
No real photos, biometric data or participant identifiers. Run: python validate.py.
"""
from dataclasses import dataclass
@dataclass
class Submission:
    id: str
    capture: str
    lighting: str
    sharp: bool
    consent: bool
    original: bool
    questionnaire: bool

def check(x):
    reasons=[]
    if x.capture not in {"front","left","right"}: reasons.append("capture not requested")
    if x.lighting not in {"indoor","outdoor"}: reasons.append("lighting not requested")
    if not x.sharp: reasons.append("blur")
    if not x.consent: reasons.append("consent missing")
    if not x.original: reasons.append("not original")
    if not x.questionnaire: reasons.append("questionnaire incomplete")
    return reasons

fixtures=[
 Submission("S01","front","indoor",True,True,True,True),
 Submission("S02","left","outdoor",True,True,True,True),
 Submission("S03","right","indoor",True,True,True,True),
 Submission("S04","front","indoor",False,True,True,True),
 Submission("S05","left","outdoor",True,False,True,True),
 Submission("S06","right","indoor",True,True,False,True),
 Submission("S07","front","outdoor",True,True,True,False),
 Submission("S08","rear","indoor",True,True,True,True),
]
if __name__=="__main__":
    decisions=[not check(x) for x in fixtures]
    assert decisions == [True,True,True,False,False,False,False,False]
    for x in fixtures:
        print(x.id, "REVIEW: "+", ".join(check(x)) if check(x) else "PASS")
    print(f"{sum(decisions)}/{len(fixtures)} eligible synthetic records")
