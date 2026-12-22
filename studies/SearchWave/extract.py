from pathlib import Path
import sys,csv,gzip,hashlib,json,os,collections
os.chdir(Path(__file__).resolve().parent)
f=Path(sys.argv[1])
m=json.load(open('manifest.json'))['files'][f.name]
with f.open('rb')as source:assert hashlib.file_digest(source,'sha256').hexdigest()==m['sha256']
counts=collections.Counter()
with f.open(newline='')as src,gzip.open('full.csv.gz','wt',newline='')as out:
 w=csv.writer(out,lineterminator='\n');w.writerow(['month','place','task','bp'])
 q=csv.reader(src);next(q)
 for i,(start,end,geo,level,cat,grain,metric,val,label,code)in enumerate(q,1):
  if cat=='onet' and level in ['global','country'] and metric=='pct' and grain=='0':
   assert abs(float(val)*100-round(float(val)*100))<1e-6
   w.writerow([start[:7],geo,code,round(float(val)*100)]);counts[level]+=1
assert i==m['rows']
print(i,counts,m['sha256'])
