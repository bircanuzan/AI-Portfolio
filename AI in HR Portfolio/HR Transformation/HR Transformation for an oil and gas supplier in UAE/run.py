import json
stages=[('document review',4,2),('medical clearance',5,4),('training verification',3,2),('site allocation',4,2)]
def ready(d): return all(d.get(k,False) for k in ('documents','medical','training','site_approval'))
cases=[dict(documents=True,medical=True,training=True,site_approval=True),dict(documents=True,medical=False,training=True,site_approval=True),dict(documents=True,medical=True,training=False,site_approval=True),dict(documents=True,medical=True,training=True,site_approval=False)]
assert [ready(c) for c in cases]==[True,False,False,False]
b=sum(x[1] for x in stages); t=sum(x[2] for x in stages)
print(json.dumps({'baseline_days':b,'future_state_days':t,'modeled_cycle_reduction_pct':round(100*(b-t)/b,1),'blocked_incomplete_cases':sum(not ready(c) for c in cases),'test_cases':len(cases)},indent=2))
