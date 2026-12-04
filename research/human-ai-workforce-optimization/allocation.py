"""Synthetic constrained task allocation: exact DP vs brute force and greedy."""
from itertools import product
from random import Random
from functools import lru_cache
import json
# Each option: human hours, AI cost units, utility. Mode 0 = unassigned.
def instance(rng,n=7):
    tasks=[]
    for _ in range(n):
        v=rng.randint(6,30); h=rng.randint(2,5); a=rng.randint(1,4)
        high=rng.random()<0.4
        tasks.append([(0,0,0),(h,0,v),(1,a,v-1) if not high else (2,a,v-1),None if high else (0,a,v-3)])
    return tasks

def score(tasks, choices, H,A):
    if len(choices)!=len(tasks): return None
    opts=[t[i] for t,i in zip(tasks,choices)]
    if any(x is None for x in opts): return None
    if sum(x[0] for x in opts)>H or sum(x[1] for x in opts)>A: return None
    return sum(x[2] for x in opts)

def solve(tasks,H,A):
    @lru_cache(None)
    def dp(i,h,a):
        if i==len(tasks): return (0,())
        candidates=[]
        for j,o in enumerate(tasks[i]):
            if o is not None and o[0]<=h and o[1]<=a:
                v,tail=dp(i+1,h-o[0],a-o[1]); candidates.append((v+o[2],(j,)+tail))
        return max(candidates)
    return dp(0,H,A)

def greedy(tasks,H,A):
    choices=[0]*len(tasks); h=a=0
    options=sorted(((o[2]/(1+o[0]+o[1]),i,j,o) for i,t in enumerate(tasks) for j,o in enumerate(t) if j and o is not None),reverse=True)
    for _,i,j,o in options:
        if choices[i]==0 and h+o[0]<=H and a+o[1]<=A:
            choices[i]=j; h+=o[0]; a+=o[1]
    return score(tasks,choices,H,A)

def run():
    rng=Random(2026); rows=[]
    for _ in range(40):
        tasks=instance(rng); H=rng.randint(5,12); A=rng.randint(3,10)
        v,path=solve(tasks,H,A)
        brute=max(s for x in product(range(4),repeat=len(tasks)) if (s:=score(tasks,x,H,A)) is not None)
        g=greedy(tasks,H,A)
        assert score(tasks,path,H,A)==v==brute and g<=v
        rows.append(dict(H=H,A=A,optimal=v,greedy=g,gap=v-g))
    return dict(instances=len(rows),matches=len(rows),assignments_checked=len(rows)*4**7,optimal_total=sum(r['optimal'] for r in rows),greedy_total=sum(r['greedy'] for r in rows),strict_improvements=sum(r['gap']>0 for r in rows),max_gap=max(r['gap'] for r in rows),rows=rows)

if __name__=='__main__':
    result=run(); assert result==run(); print(json.dumps(result,indent=2))
