import sqlite3,json
db=sqlite3.connect(':memory:'); db.execute('create table workforce(dept text, opening int, hires int, exits int)')
db.executemany('insert into workforce values(?,?,?,?)',[('Retail',320,40,32),('Operations',180,18,9),('Risk',100,10,4),('Technology',200,35,12)])
rows=db.execute('select dept,opening,hires,exits,opening+hires-exits as closing,round(100.0*exits/(opening+(hires-exits)/2.0),2) as attrition_pct from workforce').fetchall()
o,h,e,c=db.execute('select sum(opening),sum(hires),sum(exits),sum(opening+hires-exits) from workforce').fetchone(); assert (o,h,e,c)==(800,103,57,846)
assert all(r[4]>=10 for r in rows)
print(json.dumps({'opening_headcount':o,'closing_headcount':c,'exits':e,'attrition_pct':round(100*e/((o+c)/2),2),'department_metrics':[dict(zip(['department','opening','hires','exits','closing','attrition_pct'],r)) for r in rows]},indent=2))
