# SPDX-License-Identifier: MIT
"""Recalculate archived annotations; does not re-annotate footage."""
import csv, json, math, pathlib, statistics
p=pathlib.Path(__file__).resolve().parent

def p95(xs):
    a=sorted(xs); k=.95*(len(a)-1); lo=int(k)
    return a[lo]+(a[min(lo+1,len(a)-1)]-a[lo])*(k-lo)
a,b=[],[]
for r in csv.DictReader((p/'manual_bbox_samples.csv').open(encoding='utf-8', newline='')):
    c=[float(r['clay_'+k]) for k in ('x0','y0','x1','y1')]
    s=[float(r['seedance_'+k]) for k in ('x0','y0','x1','y1')]
    assert c[2]>c[0] and c[3]>c[1] and s[2]>s[0] and s[3]>s[1]
    e=100*math.hypot((s[0]+s[2]-c[0]-c[2])/2,(s[1]+s[3]-c[1]-c[3])/2)/math.hypot(320,180)
    d=100*((s[2]-s[0])*(s[3]-s[1])/((c[2]-c[0])*(c[3]-c[1]))-1)
    assert abs(e-float(r['center_error_diag_pct']))<1e-9
    assert abs(d-float(r['signed_area_error_pct']))<1e-9
    a.append(e); b.append(d)
result=dict(n=len(a),center_mean_pct=statistics.mean(a),center_p95_pct=p95(a),center_max_pct=max(a),area_signed_mean_pct=statistics.mean(b),area_absolute_mean_pct=statistics.mean(map(abs,b)),area_p95_pct=p95(b))
reference=json.loads((p/'metrics.json').read_text(encoding='utf-8'))['bbox']
for k,v in result.items(): assert math.isclose(v,reference[k],rel_tol=1e-10,abs_tol=1e-10),k
print(json.dumps(result,indent=2))
