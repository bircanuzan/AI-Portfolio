"""Synthetic HRIS/Finance reconciliation; Python 3, no dependencies."""
from collections import Counter

def reconcile(hris, finance):
    counts = Counter(r['id'] for r in hris if r['active'])
    fc = Counter(r['id'] for r in finance if r['active'])
    h, f = set(counts), set(fc)
    duplicates = sorted({k for k,v in counts.items() if v>1} | {k for k,v in fc.items() if v>1})
    return {'headcount_variance': sum(counts.values())-sum(fc.values()), 'hris_only': sorted(h-f), 'finance_only': sorted(f-h), 'duplicates': duplicates, 'release_eligible': not (h^f or duplicates)}

def release_allowed(result, independent_approval, critical_payroll_exceptions):
    return result['release_eligible'] and independent_approval and critical_payroll_exceptions == 0

if __name__ == '__main__':
    a = [{'id':'S001','active':True},{'id':'S002','active':True}]
    b = [{'id':'S001','active':True},{'id':'S003','active':True}]
    r = reconcile(a,b)
    assert r['headcount_variance']==0 and not r['release_eligible']
    assert not release_allowed(reconcile(a,a),False,0)
    assert not release_allowed(reconcile(a,a),True,1)
    assert release_allowed(reconcile(a,a),True,0)
    assert not reconcile(a+a,a)['release_eligible']
    print(r)
    print('Five control assertions passed')
