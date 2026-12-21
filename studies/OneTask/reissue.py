"""Country-level matched panel. Global rows are never countries."""
from reduce import commit, get, output, csv, Path, sys
from collections import defaultdict,Counter
from decimal import Decimal
codes=('39-3093.00','15-1252.00')
def b(v):return int(Decimal(v)*100)
def cmp(a,d):
 if a is None or d is None:return 'absent'
 return 'higher' if a>d+1 else 'lower' if d>a+1 else 'close'
if '--fetch' in sys.argv or '--build' in sys.argv:
 path=Path('../labor/june_claude_ai.csv') if '--build' in sys.argv else Path('june_claude_ai.csv')
 get(path,'https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/'+commit+'/release_2026_06_26/data/aei_claude_ai_2026-06-26.csv','f974b358bce0e5a8417510c61da4342234cd0de9d9d0b62acf4c6dbcf8ec7b68')
 rows=[['source_record','month','geo','id','published_pct']]
 for i,(start,end,geo,l,cat,h,metric,v,name,t) in enumerate(csv.reader(open(path,newline='')),1):
  if l!='country' or h!='0':continue
  if (cat,metric)==('overall','usage_pct'):t='weight'
  elif (cat,metric)!=('soc_occupation','pct') or t not in codes:continue
  rows.append([i,start[:7],geo,t,v])
 output('june_selected.csv',rows)
old=defaultdict(dict)
for r in csv.DictReader(open('june_selected.csv')):
 x=old[r['month'],r['geo']]
 assert r['id'] not in x
 x[r['id']]=b(r['published_pct'])
assert all('weight'in r for r in old.values())
new={(r['month'],r['geo']):r for r in csv.DictReader(open('geography.csv')) if r['level']=='country' and r['month']in {'2026-04','2026-05'}}
results=[['month','geo','old_attendants_bp','old_developers_bp','old_rank','new_attendants_bp','new_developers_bp','new_rank']]
for m,g in sorted(set(old)|set(new)):
 a,d=[old.get((m,g),{}).get(k)for k in codes]
 r=new.get((m,g),{})
 u,v=[int(r[k]) if r.get(k)else None for k in ['attendants','developers']]
 assert cmp(u,v)==r.get('comparison','absent')
 results.append([m,g,a,d,cmp(a,d),u,v,cmp(u,v)])
output('reissue.csv',results)
for m in ['2026-04','2026-05']:
 rows=[r for r in results if r[0]==m]
 paired=[r for r in rows if 'absent' not in r]
 print(m,'countries',sum(mm==m for mm,g in old),sum(mm==m for mm,g in new),'full higher',sum(r[4]=='higher'for r in rows),sum(r[7]=='higher'for r in rows),'both labels',sum(r[4]!='absent'for r in rows),sum(r[7]!='absent'for r in rows))
 print('matched',len(paired),Counter((r[4],r[7])for r in paired))
