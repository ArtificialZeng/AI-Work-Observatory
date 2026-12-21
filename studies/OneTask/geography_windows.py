"""Independent checks against committed public releases, separate from the assistant summaries."""
import csv,collections,calendar,re
from datetime import date,timedelta
from pathlib import Path
def read(name):
 with open(name,newline='',encoding='utf-8-sig')as f:return list(csv.DictReader(f))

p=collections.defaultdict(dict)
for r in read('geography.csv'):
 if r['level']=='country'and r['usage_pct_bp']:p[r['month']][r['geo']]=int(r['usage_pct_bp'])
months=sorted(p);g=set.intersection(*(set(x)for x in p.values()))
assert len(g)==86 and len(months)==31
def panel(m):
 w={k:p[m][k]for k in g};top=sorted(g,key=lambda k:(-w[k],k))[:5]
 return sum(w[k]for k in top)/sum(w.values()),top
a,b=map(panel,[months[0],months[-1]])
assert [round(x[0]*100,2)for x in (a,b)]==[54.77,40.82]
print('Fixed countries, normalized five-country share',a,b)
print('Declines across 20 windows of 12 monthly observations',sum(panel(y)[0]<panel(x)[0] for x,y in zip(months,months[11:])))
