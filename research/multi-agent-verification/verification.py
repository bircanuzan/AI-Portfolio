"""Exact weighted enumeration of synthetic agent votes; Python 3.10+."""
from fractions import Fraction as F
from itertools import product
import json

def evaluate(e, c):
    # Truth equally likely; shared shock flips all votes, otherwise iid errors.
    out = {k: F(0) for k in ('single_error','majority_error','unanimous_wrong','abstain')}
    for t, shock, errors in product((0,1),(0,1),product((0,1),repeat=3)):
        w = F(1,2)*(c if shock else 1-c)
        for x in errors: w *= e if x else 1-e
        votes = [t ^ (1 if shock else x) for x in errors]
        out['single_error'] += w*(votes[0]!=t)
        out['majority_error'] += w*((sum(votes)>=2)!=t)
        out['unanimous_wrong'] += w*(len(set(votes))==1 and votes[0]!=t)
        out['abstain'] += w*(len(set(votes))!=1)
    assert out['majority_error']==c+(1-c)*(3*e**2-2*e**3)
    assert out['unanimous_wrong']==c+(1-c)*e**3
    assert out['abstain']==(1-c)*3*e*(1-e)
    assert out['single_error']==c+(1-c)*e
    return {k:float(v) for k,v in out.items()}

def run():
    return [dict(e=float(e),c=float(c),**evaluate(e,c)) for e,c in product(map(F,('0.05','0.15','0.30')),map(F,('0','0.10','0.25')))]

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
