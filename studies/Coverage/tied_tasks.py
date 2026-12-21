"""Exact occupation counts over possible tie selections at three fixed task counts.
Each occupation contributes zero or one indicator. For each possible number of tie
slots used so far, retain both extremal counts. Ties are only within a single month.
"""
from collections import defaultdict,Counter
from decimal import Decimal
import csv
def read(f):
 with open(f)as fp:yield from csv.DictReader(fp)
if not __debug__:raise SystemExit("Run without -O")
codes={t['task']:t['soc']for t in read('catalog.csv')}
sizes=Counter(codes.values())
src=defaultdict(list)
for q in read('claude_ai_shares.csv'):
 if (q['level'],q['category'])!=('global','onet'):continue
 if Decimal(q['share_pct'])>0:src[q['month']].append((Decimal(q['share_pct']),codes[q['id']]))
def options(items,k):
 t=sorted(v for v,_ in items)[-k]
 hi=Counter(j for v,j in items if v>t)
 tie=Counter(j for v,j in items if v==t)
 base=sum(4*n>=sizes[j] for j,n in hi.items() if j not in tie)
 need=k-sum(hi.values())
 best={0:(base,base)}
 for j,n in tie.items():
  nxt={}
  for count,(lo,up) in best.items():
   for a in range(min(n,need-count)+1):
    p=count+a
    w=int(4*(hi[j]+a)>=sizes[j])
    l,h=nxt.get(p,(9999,-1))
    nxt[p]=min(l,lo+w),max(h,up+w)
  best=nxt
 return best[need]
assert len(src)==31 and min(map(len,src.values()))==936
results=[]
for m,it in sorted(src.items()):
    counts=Counter(j for value,j in it)
    base=sum(4*n>=sizes[j] for j,n in counts.items())
    for k in (936,624,468):
        lower,upper=options(it,k)
        results.append([m,len(it),base,k,lower,upper])
assert results[:3]==[['2024-04',979,42,936,16,42],['2024-04',979,42,624,16,42],['2024-04',979,42,468,10,16]]
assert results[-3:]==[['2026-10',1267,71,936,26,71],['2026-10',1267,71,624,15,26],['2026-10',1267,71,468,8,15]]
print('All months verified',results[:3],results[-3:])

with open('tied_tasks.csv',newline='')as fp:
    assert list(csv.reader(fp))==[['month', 'visible_tasks', 'all_qualifying', 'slots', 'min', 'max']]+[list(map(str,r)) for r in results]
