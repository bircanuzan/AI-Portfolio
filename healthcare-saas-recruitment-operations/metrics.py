import csv
from pathlib import Path
def pct(n,d): return round(100*n/d,1) if d else None
def report(r):
    a,s,m,o,h=[int(r[k]) for k in ('applications','screened','manager_interviews','offers','acceptances')]
    due,got=int(r['feedback_due']),int(r['feedback_received'])
    if not a>=s>=m>=o>=h>=0 or not due>=got>=0: raise ValueError('Invalid counts')
    return dict(role=r['role'],screen_rate=pct(s,a),manager_conversion=pct(m,s),offer_acceptance=pct(h,o),feedback_completion=pct(got,due),overdue=due-got)
if __name__=='__main__':
    with Path(__file__).with_name('pipeline.csv').open() as f: rows=[report(r) for r in csv.DictReader(f)]
    for row in rows: print(row)
    assert rows[0]['overdue']==2
    assert rows[1]['offer_acceptance']==100
    assert pct(0,0) is None
