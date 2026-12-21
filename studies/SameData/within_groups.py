"""Decompose squared differences in midranks within 2-digit SOC groups. Run from this folder with Python 3.10+."""
from pathlib import Path
from datetime import date,timedelta
from collections import defaultdict,Counter
import csv,statistics as st,calendar,bisect
if not __debug__:raise SystemExit("Run with assertions enabled.")
def rows(f):
 with open(f,newline='',encoding='utf-8-sig')as fp:return list(csv.DictReader(fp))
raw=[{r[c]:float(r[v])for r in rows(fn)}for c,v,fn in [('SOC Code','ai_applicability_score','ai_applicability_scores.csv'),('occ_code','observed_exposure','2026_03_job_exposure.csv'),('occ_code','observed_exposure','2026_12_job_exposure.csv')]]
keys=sorted(set.intersection(*(set(t)for t in raw)))
assert len(keys)==756
def rank(d):
 scores=sorted(d[k]for k in keys)
 return {k:len(keys)+.5-(bisect.bisect_left(scores,d[k])+bisect.bisect_right(scores,d[k]))/2 for k in keys}
ms,march,dec=map(rank,raw)
for b,Y in [(march,76.88),(dec,77.05)]:
 g=defaultdict(list)
 for k in keys:g[k[:2]].append(ms[k]-b[k])
 within=sum(len(l)*st.pvariance(l)for l in g.values())
 total=sum(x*x for l in g.values()for x in l)
 print('Groups, residual sum, total sum and percentage',len(g),within,total,100*within/total)
 assert round(100*within/total,2)==Y
