"""Check the same-usage score revision using the official CSV files. Python 3.10+."""
from pathlib import Path
from decimal import Decimal
import csv,json,sys,hashlib,urllib.request,statistics,collections,sqlite3
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'provenance.json').read_text())
def get(k):
 p=ROOT/k
 if not p.exists() and '--fetch' in sys.argv:
  b=urllib.request.urlopen(manifest[k]['url'],timeout=90).read()
  assert hashlib.sha256(b).hexdigest()==manifest[k]['sha256']
  p.write_bytes(b)
 if not p.exists():sys.exit('Missing '+k+'. Run python3 audit.py --fetch to download pinned public source files.')
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==manifest[k]['sha256']
 return b
def rows(k):
 get(k)
 with (ROOT/k).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def score(s):
 v=Decimal(s)*10000
 assert int(v)==v and 0<=v<=10000
 return int(v)
def gettable(tag):
 r=rows('2026_'+tag+'_job_exposure.csv')
 t={a['occ_code']:(score(a['observed_exposure']),a['title'],j) for j,a in enumerate(r,2)}
 assert len(r)==len(t)==756
 return t
def rank(t,k):return 1+sum(v[0]>t[k][0] for v in t.values())
if not __debug__:sys.exit('Enable assertions')
a,b=gettable('03'),gettable('12')
assert a.keys()==b.keys() and all(a[k][1]==b[k][1] for k in a)
data=sorted([[k,a[k][1],a[k][0],b[k][0],b[k][0]-a[k][0],rank(a,k),rank(b,k),a[k][2],b[k][2]] for k in a],key=lambda x:(-x[4],x[0]))
assert data[0][:7]==['15-1252','Software Developers',2880,6894,4014,73,4]
assert len({r[0] for r in data if r[4]==4014})==1
db=sqlite3.connect(':memory:')
db.execute('create table scores (id text primary key, old integer, new integer)')
db.executemany('insert into scores values(?,?,?)',[(k,v[0],b[k][0]) for k,v in a.items()])
two=db.execute('select id, rank() over(order by old desc),rank() over(order by new desc) from scores').fetchall()
assert sorted(two)==sorted((r[0],r[5],r[6]) for r in data)
out=dict(count=len(data),raised=sum(r[4]>0 for r in data),lowered=sum(r[4]<0 for r in data),unchanged=sum(r[4]==0 for r in data),correlation=statistics.correlation([r[2] for r in data],[r[3] for r in data]),old50=sum(r[2]>=5000 for r in data),new50=sum(r[3]>=5000 for r in data),enter50=sum(r[2]<5000<=r[3] for r in data),exit50=sum(r[3]<5000<=r[2] for r in data))
assert [out[k] for k in ['raised','lowered','unchanged','old50','new50','enter50','exit50']]==[90,1,665,11,19,8,0]
print(out)
print(data[0])
if '--fetch' in sys.argv or all((ROOT/k).is_file() for k in manifest):
 for k in manifest:get(k)
 for k in ('job_exposure.csv','task_penetration.csv'):
  assert get('original_'+k)==get('2026_03_'+k)
 matches=rows('2026_12_task_matches.csv')
 methods=collections.defaultdict(set)
 for r in matches:
  if '15-1252.00' in [c.strip() for c in r['onetsoc_code_27_2'].split(';')]:methods[r['task_27_2']].add(r['match'])
 old,new=[{r['task']:score(r['penetration']) for r in rows('2026_'+t+'_task_penetration.csv')} for t in ('03','12')]
 rose=[k for k in methods if new[k]>old[k]]
 print('Target texts, increased, zero-to-positive, increase linked to embedding',len(methods),len(rose),sum(old[k]==0 for k in rose),sum('embedding' in methods[k] for k in rose))
 assert len(methods)==19 and len(rose)==6 and all('embedding' in methods[k] for k in rose)
 assert sum(old[k]==0 for k in rose)==4
 print('Both archived March tables equal the March originals byte for byte.')
if '--build' in sys.argv:
 (ROOT/'summary.json').write_text(json.dumps(dict(out,records=data),ensure_ascii=False))
 with (ROOT/'revisions.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['SOC','Occupation','March_bp','December_bp','Change_bp','March_rank','December_rank','March_line','December_line']);w.writerows(data)
else:
 z=json.loads((ROOT/'summary.json').read_text())
 assert z.pop('records')==data
 for k in out:assert abs(z[k]-out[k])<1e-10
 print('Matched all 756 published occupations and ranks.')
