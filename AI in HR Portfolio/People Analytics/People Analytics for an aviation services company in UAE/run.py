import sqlite3,json
db=sqlite3.connect(':memory:'); db.execute('create table station(name text,demand int,capacity int,qualified int,required int,extra int)')
db.executemany('insert into station values(?,?,?,?,?,?)',[('A',1200,1050,54,60,100),('B',950,980,47,50,0),('C',800,720,35,40,60)])
rows=db.execute('select name,max(demand-capacity,0),max(demand-capacity-extra,0),qualified,required from station').fetchall()
b=sum(r[1] for r in rows); t=sum(r[2] for r in rows); q=sum(r[3] for r in rows); req=sum(r[4] for r in rows)
assert (b,t,q,req)==(230,70,136,150)
print(json.dumps({'baseline_uncovered_shift_hours':b,'scenario_uncovered_shift_hours':t,'modeled_gap_reduction_pct':round(100*(b-t)/b,1),'skills_coverage_pct':round(100*q/req,1)},indent=2))
