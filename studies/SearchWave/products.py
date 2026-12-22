from collections import defaultdict
import csv,gzip,statistics
from pathlib import Path
r=[]
for name in ['full','1p_api','claude_code']:
 months=defaultdict(dict)
 for v in csv.DictReader(gzip.open(''+name+'.csv.gz','rt')):
  if v['place']=='GLOBAL' and v['month']>='2026-04':
   months[v['month']][v['task']]=int(v['bp'])
 assert len(months)==7
 for m,q in sorted(months.items()):
  x=q.get('16221')
  r.append([name,m,len(q),x,1+sum(z>x for z in q.values())if x!=None else None,sum(z>=x for z in q.values())if x!=None else None,max(q,key=q.get),max(q.values())])
 print(name,[(a[3],a[4],a[6]) for a in r[-7:]])
with open('products.csv','w')as f:
 w=csv.writer(f);w.writerow('product month tasks search_bp first_rank last_rank top_task top_bp'.split());w.writerows(r)
