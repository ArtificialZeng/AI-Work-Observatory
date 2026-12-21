"""Exact comparisons of percentages as published, not inferred user counts."""
import csv,json,sys,sqlite3,io,collections
from decimal import Decimal
from pathlib import Path
from reduce import output,source
root=Path(__file__).resolve().parent
def rows(name):
 with (root/name).open(encoding='utf8',newline='')as f:yield from csv.DictReader(f)
def bp(v):
 x=Decimal(v)*100
 assert 0<=x<=10000 and int(x)==x
 return int(x)
def write(name,b):
 p=root/name
 if '--build'in sys.argv:p.write_bytes(b)
 assert p.read_bytes()==b,name
def emit(name,recs):
 output(name,[list(recs[0])]+[list(r.values())for r in recs])
a,b,c,d='39-3093.00','15-1252.00','15-1251.00','15-1253.00'
catalog={r['task']:r for r in rows('catalog.csv')}
assert len(catalog)==18796 and catalog['4466']['multiplicity']=='1' and catalog['4466']['soc']==a
assert all(catalog[k]['soc']==v for k,v in [('21670',b),('4466',a)])
db=sqlite3.connect(':memory:')
db.execute('create table obs(channel,month,geo,scale,cat,id,s integer,primary key(channel,month,geo,cat,id))')
global_data=collections.defaultdict(dict)
local=collections.defaultdict(dict)
total=0
for k in source:
 for r in rows(k+'_shares.csv'):
  geo,level,m,j,t,v=[r[p]for p in ['geography','level','month','category','id','share_pct']]
  x=bp(v)
  db.execute('insert into obs values(?,?,?,?,?,?,?)',(k,m,geo,level,j,t,x))
  if level=='global':
   assert geo=='GLOBAL'
   if j=='onet':assert t in catalog
   global_data[k,m,j][t]=x
  else:
   assert k=='claude_ai'
   local[level,m,geo][t]=x
  total+=1
q='select channel,month,id,rank() over (partition by channel,month,cat order by s desc) from obs where scale="global"'
ranks={(k,m,t):n for k,m,t,n in db.execute(q)}
def rank(k,m,table,t):
 if t not in table:return None
 n=1+sum(v>table[t]for v in table.values())
 assert n==ranks[k,m,t]
 return n
records=[]
for k,m in sorted({(k,m)for k,m,j in global_data}):
 soc=global_data[k,m,'soc_occupation'];task=global_data[k,m,'onet']
 three=sum(soc[z]for z in [b,c,d]) if all(z in soc for z in [b,c,d])else None
 jobtasks=[(v,i)for i,v in task.items()if catalog[i]['soc']==a]
 big=max(jobtasks)if jobtasks else(None,None)
 assert all(x in soc for x in (a,b,c,d)) and '4466'in task
 records.append(dict(channel=k,month=m,labels=len(soc),tasks=len(task),
  attendants=soc[a],software_developers=soc[b],programmers=soc[c],software_qa=soc[d],three_labels=three,
  customer_inquiries=task['4466'],rank_attendants=rank(k,m,soc,a),rank_developers=rank(k,m,soc,b),rank_4466=rank(k,m,task,'4466'),
  largest_task=big[1],codes_at_attendant_value=sum(v==soc[a]for v in soc.values()),codes_at_dev_value=sum(v==soc[b] for v in soc.values())))
assert len(records)==45
emit('monthly.csv',records)
# Pair published values. With a one-basis-point difference the rounding intervals touch.
def result(r):
 if a not in r or b not in r:return 'absent'
 x=r[a]-r[b]
 return 'higher' if x>1 else 'lower' if x< -1 else 'close'
def classify(z):
 cnt=collections.Counter(map(result,z))
 return [len(z),*(cnt[k] for k in ('higher','lower','close','absent'))]
panel=[];georecs=[]
for (level,m,geo),r in sorted(local.items()):
 if level=='country' and 'usage_pct' not in r:continue
 georecs.append(dict(level=level,month=m,geo=geo,usage_pct_bp=r.get('usage_pct'),attendants=r.get(a),developers=r.get(b),inquiries=r.get('4466'),comparison=result(r)))
emit('geography.csv',georecs)
for level in ['country','subregion']:
 months=sorted({m for lev,m,g in local if level==lev})
 for m in months:
  z={g:r for (lev,month,g),r in local.items()if lev==level and month==m and (level!='country'or'usage_pct'in r)}
  n,h,l,t,missing=classify(z.values())
  covered=[r for r in z.values()if a in r and b in r]
  weight=sum(r.get('usage_pct',0)for r in covered)
  observed=sum(a in r and b in r and '4466'in r for r in z.values())
  near=sum(abs(r[a]-r['4466'])<=1 for r in covered if '4466'in r)
  panel.append(dict(level=level,month=m,available=n,paired=len(covered),higher=h,lower=l,close=t,absent=missing,
   published_usage_bp=weight if level=='country' else None,with_task=observed,task_within_bp=near))
emit('markets.csv',panel)
for k in source:
 sub=[r for r in records if r['channel']==k]
 print(k,len(sub),'attendants > developers',sum(r['attendants']>r['software_developers'] for r in sub),'exceeds three',sum(r['attendants']>r['three_labels']for r in sub),'4466 top',sum(r['largest_task']=='4466'for r in sub),'max distance bp',max(abs(r['attendants']-r['customer_inquiries'])for r in sub))
 print(sub[-1])
print('geographic observations',len(georecs),'published rows',total)
print([r for r in panel if r['level']=='country'][-1])
print('done')
