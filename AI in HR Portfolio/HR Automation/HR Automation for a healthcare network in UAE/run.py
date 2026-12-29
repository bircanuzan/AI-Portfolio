import json
def route(text):
    x=text.lower()
    if any(k in x for k in ('medical','grievance','salary dispute','harassment')): return 'human_review'
    if 'leave' in x: return 'leave'
    if 'letter' in x: return 'documents'
    if 'onboarding' in x: return 'onboarding'
    return 'human_review'
cases=[('leave balance','leave'),('employment letter','documents'),('onboarding access','onboarding'),('medical document','human_review'),('salary dispute','human_review'),('leave grievance','human_review'),('unclear request','human_review'),('harassment report','human_review')]
results=[route(t)==e for t,e in cases]; assert all(results)
regular=sum(e!='human_review' for _,e in cases); baseline=8*10; scenario=regular*3+(8-regular)*10
print(json.dumps({'test_cases':len(cases),'routing_accuracy_pct':100*sum(results)/len(cases),'human_review_cases':8-regular,'modeled_touch_time_reduction_pct':round(100*(baseline-scenario)/baseline,1)},indent=2))
