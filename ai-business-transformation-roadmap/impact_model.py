"""Synthetic AI transformation benefit scenarios."""
def assess(monthly_tasks, baseline_min, assisted_min, review_min, adoption, hourly_cost, platform_monthly, quality_pass, risk_approved):
    if not 0 <= adoption <= 1 or min(monthly_tasks,baseline_min,assisted_min,review_min,hourly_cost,platform_monthly)<0:
        raise ValueError("Invalid assumptions")
    hours=monthly_tasks*adoption*(baseline_min-assisted_min-review_min)/60
    annual_value=12*(hours*hourly_cost-platform_monthly)
    return {"annual_capacity_hours":round(hours*12,2),"annual_net_capacity_value":round(annual_value,2),"recommendation":"CONTROLLED SCALE REVIEW" if quality_pass and risk_approved and annual_value>0 else "HOLD AND REVIEW"}

if __name__=="__main__":
    for adoption in (.25,.5,.75):
        print(adoption,assess(1200,20,8,4,adoption,35,1200,True,True))
    assert assess(1200,20,8,4,.5,35,1200,True,True)["annual_capacity_hours"]==960
    assert assess(1200,20,8,4,.5,35,1200,False,True)["recommendation"]=="HOLD AND REVIEW"
