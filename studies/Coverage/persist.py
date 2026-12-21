"""Occupation-level timeline from published O*NET task IDs. No user-level data."""
from reduce import csv,output,base,sys
import collections,itertools,sqlite3
from decimal import Decimal
def rows(f):
 with open(f,encoding='utf8',newline='')as fp:yield from csv.DictReader(fp)
catalog={r['task']:r for r in rows('catalog.csv')}
names={r['soc']:r['occupation']for r in catalog.values()}
count=collections.Counter(r['soc']for r in catalog.values())
assert len(catalog)==18796 and len(count)==923
published=collections.defaultdict(dict)
for r in rows('claude_ai_shares.csv'):
 if r['level']!='global'or r['category']!='onet':continue
 k=r['month'];t=r['id'];val=Decimal(r['share_pct'])*100
 assert t in catalog and t not in published[k]and val==int(val)
 published[k][t]=int(val)
months=sorted(published)
assert months==[f'{2024+(i+3)//12}-{(i+3)%12+1:02}'for i in range(31)]
def run(bp,den):
 totals=collections.Counter();used=set();track=collections.defaultdict(list);series=[]
 for m in months:
  observed={t for t,x in published[m].items() if x>=bp}
  size=collections.Counter(catalog[t]['soc'] for t in observed)
  totals.update(catalog[t]['soc']for t in observed-used);used.update(observed)
  for j,n in count.items():track[j].append((size[j],totals[j]))
  row=[bp,100//den,m]
  for outside in [False,True]:
   pool={j for j in count if not(outside and j.startswith('15-'))}
   row.extend((len(pool),sum(size[j]*den>=count[j]for j in pool),sum(totals[j]*den>=count[j]for j in pool)))
  series.append(row)
 matrix=[];follow=[[] for _ in range(3)]
 for j,t in sorted(track.items()):
  n=count[j];need=(n+den-1)//den
  first=next((i for i,(v,c)in enumerate(t) if c>=need),None)
  hit=[int(v>=need)for v,c in t]
  span=max([sum(block)for yes,block in itertools.groupby(hit)if yes]or[0])
  wins=[]
  for idx,h in enumerate([3,6,12]):
   if first and first+h<=len(t):
    q=sum(hit[first:first+h]);wins.append(q);follow[idx].append(q)
   else:wins.append(None)
  matrix.append([j,names[j],n,need,months[first]if first!=None else '',sum(hit),span,sum(hit[-3:]),*wins,*[v for v,c in t]])
 return series,matrix,follow
series=[['minimum_displayed_bp','coverage_pct','month','denominator','monthly','cumulative','ex15_denominator','ex15_monthly','ex15_cumulative']]
summary=[['min_bp','threshold_pct','months_in_window','eligible','none','some','all','at_least_half']]
for bp,den in itertools.product([1,0,2],[4,2]):
 ss,matrix,follow=run(bp,den)
 series.extend(ss)
 for h,seq in zip([3,6,12],follow):
  row=[bp,100//den,h,len(seq),seq.count(0),len(seq)-seq.count(0)-seq.count(h),seq.count(h),sum(2*k>=h for k in seq)]
  summary.append(row)
  if bp==1 and den==4:print(row)
 if bp==1 and den==4:
  main=matrix
  assert ss[0][4:6]==[42,42] and ss[-1][4:7]==[71,97,887] and ss[-1][-1]==71
  cases=[r for r in matrix if r[4]]
  assert len(cases)==97 and sum(r[5]==0 for r in cases)==7 and sum(r[7]==3 for r in cases)==64
  assert summary[2][3:7]==[48,10,23,15]
  assert [r[4]for r in matrix if r[0]in ['17-2061.00','17-2141.00','27-4032.00']]==['2026-09','2026-08','2026-09']
 if bp==1 and den==2:assert ss[-1][5]==16 and ss[-1][-1]==6
output('occupation_path.csv',[['soc','title','tasks','needed','first_cumulative','monthly_hits','longest_run','hits_last3','first3','first6','first12',*months]]+main)
output('coverage_series.csv',series)
output('window.csv',summary)
# Independent SQL aggregation checks every monthly count and cumulative entry date.
db=sqlite3.connect(':memory:')
db.executescript('CREATE TABLE d(t TEXT PRIMARY KEY,j TEXT); CREATE TABLE a(m TEXT,t TEXT,PRIMARY KEY(m,t));')
db.executemany('INSERT INTO d VALUES (?,?)',((t,r['soc'])for t,r in catalog.items()))
db.executemany('INSERT INTO a VALUES (?,?)',((m,t)for m,vals in published.items()for t,v in vals.items()if v>0))
counts={(j,m):n for j,m,n in db.execute('SELECT j,m,count(*) FROM a JOIN d USING(t) GROUP BY j,m')}
cross=dict(db.execute("""WITH sizes AS (SELECT j,count(*) n FROM d GROUP BY j),
 firsts AS (SELECT j,t,min(m) m FROM a JOIN d USING(t) GROUP BY j,t),
 path AS (SELECT j,m,count(*) over(partition by j order by m) k FROM firsts)
 SELECT j,min(m) FROM path JOIN sizes USING(j) WHERE k*4>=n GROUP BY j"""))
for r in main:
 assert cross.get(r[0],'')==r[4]and all(counts.get((r[0],m),0)==r[11+i]for i,m in enumerate(months))
print('SQL confirmed',len(cross),'ever crossing and',len(main)*len(months),'occupation-month counts.')
