from datetime import date
from collections import defaultdict
import gzip,csv,numpy as np,statistics
data=defaultdict(dict)
for r in csv.DictReader(gzip.open('full.csv.gz','rt')):
 if r['month']in ('2026-01','2026-06'):data[r['place'],r['month']][r['task']]=int(r['bp'])
for lower in [50,100,200]:
 values=[]
 for g in sorted(set(k[0]for k in data)-{'GLOBAL'}):
  v=[data[k,m]for m in ('2026-01','2026-06')for k in (g,'GLOBAL')]
  if min(map(len,v))<lower:continue
  j=set.intersection(*[set(i)for i in v])
  def tv(ex):
   s=np.array([[d[k]for k in j-ex]for d in v],float)
   s/=s.sum(axis=1,keepdims=True)
   return abs(s[::2]-s[1::2]).sum(axis=1)/2
  values.append([g,*tv(set()),*tv({'16221'})])
 print('minimum labels',lower,len(values))
 for i in [1,3]:
  print('start end median delta and declines',*[round(statistics.median(r[j]for r in values),5) for j in [i,i+1]],round(statistics.median(r[i+1]-r[i]for r in values),6),sum(r[i+1]<r[i] for r in values))
