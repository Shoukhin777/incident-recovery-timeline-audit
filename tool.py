# Created and owned by Shoukhin.
"""Audit explicitly recorded incident milestones."""
import argparse,json
from fractions import Fraction
def uint(x):
    if type(x) is not int or not 0<=x<=2**63-1:raise ValueError("invalid timestamp or duration")
    return x
def q(values):
    if not values:return None
    f=Fraction(sum(values),len(values));return {"numerator":f.numerator,"denominator":f.denominator}
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    now=uint(d.get("as_of"));default=uint(d.get("default_rto_seconds"));items=d.get("incidents")
    if not isinstance(items,list) or len(items)>100000:raise ValueError("invalid incidents")
    seen=set();rows=[];detect=[];restore=[]
    for x in items:
        if not isinstance(x,dict):raise ValueError("invalid incident")
        i=x.get("id")
        if not isinstance(i,str) or not i.strip() or len(i)>200 or i in seen:raise ValueError("invalid incident ID")
        seen.add(i);a=uint(x.get("started_at"));b=x.get("detected_at");c=x.get("restored_at")
        if b is not None:b=uint(b)
        if c is not None:c=uint(c)
        if a>now or b is not None and not a<=b<=now or c is not None and not a<=c<=now or b is not None and c is not None and b>c:
            raise ValueError("inconsistent incident chronology")
        limit=uint(x.get("rto_seconds",default));duration=(now if c is None else c)-a
        if b is not None:detect.append(b-a)
        if c is not None:restore.append(c-a)
        status=("open_overdue" if duration>limit else "open_within_budget") if c is None else ("restored_late" if duration>limit else "restored_within_rto")
        rows.append({"id":i,"detection_seconds":None if b is None else b-a,"restoration_seconds":None if c is None else c-a,
                     "elapsed_seconds":duration,"rto_seconds":limit,"status":status})
    return {"incident_count":len(rows),"restored_count":len(restore),"detected_count":len(detect),
            "mean_detection_seconds":q(detect),"mean_restoration_seconds":q(restore),
            "overdue_count":sum(r["status"] in ("open_overdue","restored_late") for r in rows),
            "incidents":sorted(rows,key=lambda r:r["id"])}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid incident chronology")
if __name__=="__main__":main()
