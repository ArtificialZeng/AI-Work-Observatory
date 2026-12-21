"""Recalculate fixed-weight descriptive comparisons against BLS Table 1.2."""
from decimal import Decimal
from pathlib import Path
import csv,json,hashlib,sqlite3,sys
ROOT=Path(__file__).resolve().parent
if not __debug__:sys.exit('Enable assertions')
def rows(name):
 with (ROOT/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def jobs():
 weight=rows('nem2025.csv')
 w={x['occ_code']:int(x['jobs_2025']) for x in weight}
 assert len(w)==len(weight)==831 and sum(w.values())==170267200
 assert hashlib.sha256((ROOT/'nem2025.csv').read_bytes()).hexdigest()=='2da2ce0ae9cb24e30f8f1394aab0fd5a771cbfebcc4171cc4277950f947cbef2'
 def get(t):return {i['occ_code']:int(Decimal(i['observed_exposure'])*10000) for i in rows('2026_'+t+'_job_exposure.csv')}
 a,b=map(get,('03','12'))
 assert set(a)==set(b) and len(a)==756 and set(a)-set(w)=={'11-1031'}
 z=[(k,w[k],a[k],b[k]) for k in sorted(a.keys()&w.keys())]
 db=sqlite3.connect(':memory:')
 db.execute('create table weighted(code text primary key,jobs integer,mar integer,dec integer)')
 db.executemany('insert into weighted values (?,?,?,?)',z)
 assert db.execute('select count(*),sum(jobs) from weighted').fetchone()==(755,154223400)
 summary=[]
 for threshold in [2500,4000,4500,4900,5000,5100,5500,6000,7000]:
  c=[r for r in z if r[2]<threshold<=r[3]]
  assert not [r for r in z if r[3]<threshold<=r[2]]
  assert not [k for k in a if k not in w and (a[k]>=threshold or b[k]>=threshold)]
  vals=[sum(r[1] for r in z if r[v]>=threshold) for v in [2,3]]
  diff=sum(r[1] for r in c)
  assert vals[1]-vals[0]==diff
  sql=db.execute('select sum(jobs*(mar>=?)),sum(jobs*(dec>=?)),sum(jobs*(mar<? and dec>=?)) from weighted',[threshold]*4).fetchone()
  assert sql==tuple(vals+[diff])
  summary.append([threshold//100,len(c),*vals,diff])
  if threshold==5000:
   cross=c
   assert summary[-1]==[50,8,6022800,8672700,2649900]
 assert sum(r[1] for r in cross if r[0]!='15-1252')==932100
 return dict(cutoffs=summary,entrants=[list(r) for r in cross],weighted_mean=[sum(r[1]*r[j] for r in z)/sum(r[1] for r in z)/10000 for j in [2,3]])
if __name__=='__main__':
 result=jobs()
 path=ROOT/'weighted.json'
 if '--build' in sys.argv:path.write_text(json.dumps(result,indent=2))
 else:assert result==json.loads(path.read_text())
 print('Cutoff (%), new entrants, jobs in March group, jobs in December group, difference')
 for r in result['cutoffs']:print(*r)
 print('At 50%, entrants by SOC, 2025 jobs and March / December scores in basis points:',result['entrants'])
 print('Employment-weighted scores for matched codes:',result['weighted_mean'])
