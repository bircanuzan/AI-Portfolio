"""Run with python3 evaluate.py. Uses only Python standard library and published input CSV."""
import csv, sqlite3, pathlib, math
p=pathlib.Path(__file__).parent
with (p/'source.csv').open(newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==2 and {r['year'] for r in rows}=={'2024','2025'}
assert all(v.strip() for r in rows for v in r.values())
conn=sqlite3.connect(':memory:')
conn.executescript((p/'analysis.sql').read_text())
for r in rows:
    year=int(r['year']); vals=tuple(int(v) for v in r.values())
    assert conn.execute('select * from annual where year=?',(year,)).fetchone()==vals
a,b=[dict(zip(('year','revenue','income','adjusted','margin','load','prasm','trasm','casm'),r)) for r in conn.execute('select * from metrics order by year')]
expected={'revenue_2025_usd_m':b['revenue'],'operating_income_2025_usd_m':b['income'],'revenue_growth_pct':100*(b['revenue']/a['revenue']-1),'margin_2025_pct':b['margin'],'margin_change_pp':b['margin']-a['margin'],'load_factor_2025_pct':b['load'],'prasm_2025_cents':b['prasm'],'operating_income_change_usd_m':b['income']-a['income']}
candidate={'revenue_2025_usd_m':58287,'operating_income_2025_usd_m':5822,'revenue_growth_pct':2.79,'margin_2025_pct':9.19,'margin_change_pp':-5.53,'load_factor_2025_pct':119.42,'prasm_2025_cents':17.37,'operating_income_change_usd_m':173}
# Deliberately flawed AI-authored challenge sample, not output of a separately tested model.
with (p/'reference_kpis.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['metric','expected']);w.writerows((k,round(v,2)) for k,v in expected.items())
with (p/'evaluation_report.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['metric','candidate','reference','pass','corrected','corrected_pass'])
 for k,v in expected.items():
  tolerance=0.011 if k.endswith(('_pct','_pp','_cents')) else 0
  fixed=round(v,2);w.writerow([k,candidate[k],fixed,abs(candidate[k]-v)<=tolerance,fixed,abs(fixed-v)<=tolerance])
def score(d): return sum(abs(d[k]-v)<=(0.011 if k.endswith(('_pct','_pp','_cents')) else 0) for k,v in expected.items())
assert score(candidate)==4
assert score({k:round(v,2) for k,v in expected.items()})==8
print('Source rows reconciled: 2/2; challenge checks: 4/8; corrected: 8/8')
