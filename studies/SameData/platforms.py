"""Independent checks of the two current occupational comparisons using frozen inputs."""
import csv,statistics,math,collections,hashlib,json
from pathlib import Path
from decimal import Decimal as D
def read(path):
 with open(path,encoding='utf8',newline='') as f:yield from csv.DictReader(f)
def check_rank():
 ms={r['SOC Code']:D(r['ai_applicability_score'])for r in read('ai_applicability_scores.csv')}
 assert hashlib.sha256(Path('ai_applicability_scores.csv').read_bytes()).hexdigest()=='204c7e6a5ec704156212f88a6282dba7508c8b90e5df7c0d590088b2b44aa7d2'
 scores=[ms]
 for file in ('2026_03_job_exposure.csv','2026_12_job_exposure.csv'):
  p=Path('.')/file
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.load(open('provenance.json'))[file]['sha256']
  scores.append({r['occ_code']:D(r['observed_exposure'])for r in read(p)})
 occ=sorted(set.intersection(*(set(s)for s in scores)))
 assert len(occ)==756
 def ranks(s):
  values=sorted([s[k]for k in occ],reverse=True)
  return [1+values.index(s[k])+(values.count(s[k])-1)/2 for k in occ]
 r=list(map(ranks,scores))
 for i,j in [(0,1),(0,2),(1,2)]:
  corr=statistics.correlation(r[i],r[j])
  assert round(corr,6)=={(0,1):0.579483,(0,2):0.598751,(1,2):0.967577}[i,j]
  x=[]
  for k in [50,76,151]:
   def top(a):
    t={v for v,y in zip(occ,r[a])if y<=k}
    return t
   a,b=top(i),top(j)
   x.append([len(a&b),len(a),len(b)])
  assert [a[0]for a in x[:2]]=={(0,1):[14,22],(0,2):[13,25],(1,2):[42,64]}[i,j]
  print(i,j,round(corr,6),x)
 def delta(k):
  return abs(r[2][k]-r[0][k])-abs(r[1][k]-r[0][k])
 for subset in [range(len(occ)),[i for i,k in enumerate(occ) if scores[1][k]!=scores[2][k]]]:
  print('N',len(subset),'closer',sum(delta(k)<0 for k in subset),'further',sum(delta(k)>0 for k in subset))

check_rank()
