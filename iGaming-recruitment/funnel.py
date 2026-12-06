import csv
from pathlib import Path

def rate(n,d):
    return round(100*n/d,1) if d else None

def report(r):
    s=[int(r[k]) for k in ("sourced","replied","screened","panel","offers","accepted")]
    if any(v<0 for v in s) or any(a<b for a,b in zip(s,s[1:])):
        raise ValueError("Invalid funnel counts")
    due,done=int(r["scorecards_due"]),int(r["scorecards_complete"])
    if not 0<=done<=due: raise ValueError("Invalid scorecard counts")
    aging=int(r["days_open"])
    flags=[]
    if aging>40 and s[-1]==0: flags.append("Review stalled search")
    if done<due: flags.append("Complete scorecards")
    if s[0] and rate(s[1],s[0])<25: flags.append("Review sourcing and message")
    return {"req":r["req"],"response_pct":rate(s[1],s[0]),"screen_to_panel_pct":rate(s[3],s[2]),"offer_accept_pct":rate(s[-1],s[-2]),"scorecard_completion_pct":rate(done,due),"flags":flags}

if __name__=="__main__":
    with (Path(__file__).parent/"pipeline.csv").open() as f:
        results=[report(r) for r in csv.DictReader(f)]
    for r in results: print(r)
    assert results[0]["offer_accept_pct"]==100
    assert "Review stalled search" in results[1]["flags"]
    assert results[3]["offer_accept_pct"] is None
    assert rate(0,0) is None
