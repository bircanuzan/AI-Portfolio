import json
events=[('E1',True,True,True),('E2',True,False,True),('E3',False,True,True),('E4',True,True,False),('E1',True,True,True),('E5',True,True,True)]
seen=set(); audit=[]; duplicate=0
for id,docs,manager,payroll in events:
    if id in seen: duplicate+=1; continue
    seen.add(id); audit.append((id,'ready' if docs and manager and payroll else 'HR_review'))
assert dict(audit)=={'E1':'ready','E2':'HR_review','E3':'HR_review','E4':'HR_review','E5':'ready'} and duplicate==1
print(json.dumps({'input_events':len(events),'unique_cases':len(audit),'duplicate_events_suppressed':duplicate,'exceptions_escalated':sum(x[1]=='HR_review' for x in audit),'ready_cases':sum(x[1]=='ready' for x in audit),'decision_test_accuracy_pct':100},indent=2))
