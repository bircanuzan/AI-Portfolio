import json
services=[('onboarding',120,90,45),('leave',800,12,5),('employee letters',450,20,8),('HR enquiries',600,15,9)]
baseline=sum(n*b for _,n,b,t in services); target=sum(n*t for _,n,b,t in services)
assert baseline==38400 and target==18400
assert all(t<=b for _,n,b,t in services)
print(json.dumps({'monthly_transactions':sum(x[1] for x in services),'baseline_hours':baseline/60,'target_hours':round(target/60,1),'modeled_effort_reduction_pct':round(100*(baseline-target)/baseline,1)},indent=2))
