"""Recompute concentration from the exact country panel. Never impute absent rows."""
from reduce import csv,output
from collections import defaultdict
from decimal import Decimal as D
def ratio(n,d):return round(D(n)/D(d),6)
panel=defaultdict(dict)
for r in csv.DictReader(open('geography.csv')):
 if r['level']!='country':continue
 month=panel[r['month']]
 assert r['geo']not in month
 month[r['geo']]=int(r['usage_pct_bp'])
fixed=set.intersection(*map(set,panel.values()))
assert len(fixed)==86 and len(panel)==31 and 'USA'in fixed
result=[['month','published','all_bp','fixed_bp','others_bp','fixed_top5_pct','fixed_hhi','ex_USA_top5_pct','ex_USA_hhi','fixed_top5_codes']]
for m,r in sorted(panel.items()):
 codes=sorted(fixed,key=lambda k:(-r[k],k))
 all_bp=sum(r.values())
 a=sum(r[k]for k in fixed)
 row=[m,len(r),all_bp,a,all_bp-a]
 for subset in [codes,[k for k in codes if k!='USA']]:
  shares=[r[k]for k in subset]
  row.extend([ratio(100*sum(shares[:5]),sum(shares)),ratio(10000*sum(x*x for x in shares),sum(shares)**2)])
 row.append(' '.join(codes[:5]))
 result.append(row)
 if m in {'2024-04','2024-06','2026-02','2026-10'}:print(row)
output('fixed.csv',result)
