"""Extract selected aggregate data from the public AEI release. Python 3, standard library."""
import csv,hashlib,json,os,subprocess,sys,io,tempfile,zipfile
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
commit='f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9'
url=f'https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/{commit}/v1.0/'
manifest=json.loads(Path('manifest.json').read_text())
source=['claude_code','1p_api','claude_ai']
def digest(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for buf in iter(lambda:f.read(1024*1024),b''):h.update(buf)
 return h.hexdigest()
def get(path,link,sha):
 if not path.is_file():
  if '--fetch' not in sys.argv:raise FileNotFoundError(str(path))
  with tempfile.TemporaryDirectory(dir=base)as td:
   tmp=Path(td)/path.name
   subprocess.run(['curl','-fsSL','--retry','2','--max-time','1800',link,'-o',tmp],check=True)
   assert digest(tmp)==sha
   tmp.replace(path)
 assert digest(path)==sha,path
 return path
def output(name,rows):
 out=io.StringIO(newline='')
 w=csv.writer(out,lineterminator='\n');w.writerows(rows)
 target=Path(name);b=out.getvalue().encode()
 if '--build'in sys.argv:target.write_bytes(b)
 assert target.read_bytes()==b,name
def reduce(k):
 meta=manifest['files'][k+'.csv']
 path=get(Path(k+'.csv'),url+k+'.csv',meta['sha256'])
 rows=[['source_record','month','geography','level','category','id','share_pct']]
 detail=[['source_record','month','category','id','label','metric','value']]
 people={'33-3012.00','39-3093.00','15-1252.00','15-1251.00','15-1253.00','15-1299.03','51-8021.00'}
 tasks={'15261','4466','21670','16221','10475'}
 with open(path,encoding='utf8',newline='')as f:
  q=csv.reader(f)
  assert next(q)==list(manifest['schema'])
  for i,(start,end,geo,level,cat,grain,metric,val,label,code)in enumerate(q,2):
   if level=='global' and ((cat=='overall' and grain=='0')or(cat=='soc_occupation' and grain=='1' and code=='33' and metric!='pct')):
    detail.append((i,start[:7],cat,code,label,metric,val))
   if level=='global'and grain=='1'and cat=='soc_occupation'and metric=='pct':
    rows.append((i,start[:7],geo,level,'major',code,val))
    detail.append((i,start[:7],'major',code,label,metric,val))
   if grain!='0':continue
   if level=='country' and cat=='overall' and metric=='usage_pct':
    rows.append((i,start[:7],geo,level,'weight','usage_pct',val));continue
   if cat not in ('soc_occupation','onet'):continue
   selected=code in (people if cat=='soc_occupation' else tasks)
   if level=='global' and selected:detail.append((i,start[:7],cat,code,label,metric,val))
   if metric!='pct':continue
   if level=='global' or level=='country' and selected or level=='subregion' and geo.startswith('US-') and selected:
    rows.append((i,start[:7],geo,level,cat,code,val))
 assert i-1==meta['rows']
 output(k+'_shares.csv',rows)
 output(k+'_details.csv',detail)
 print(k,i-1,len(rows)-1,len(detail)-1,flush=True)
def onet():
 name='db_30_2_text.zip'
 where=base.parent/'labor'/name if '--build'in sys.argv else base/name
 z=zipfile.ZipFile(get(where,'https://www.onetcenter.org/dl_files/database/'+name,'b5479271931796b838f7173dc0f673a9ec961b7833ac87168fd11e92e7453741'))
 def read(name):return list(csv.DictReader(io.StringIO(z.read('db_30_2_text/'+name+'.txt').decode()),delimiter='\t',quoting=csv.QUOTE_NONE))
 titles={r['O*NET-SOC Code']:r['Title']for r in read('Occupation Data')}
 tasks=read('Task Statements')
 output('anchor.csv',[['soc','task','text','type','date']]+[(r['O*NET-SOC Code'],r['Task ID'],r['Task'],r['Task Type'],r['Date'])for r in tasks if r['O*NET-SOC Code'] in {'33-3012.00','39-3093.00','31-1131.00','37-1011.00','51-8021.00','49-9099.01'}])
 counts={}
 for r in tasks:counts[r['Task']]=counts.get(r['Task'],0)+1
 output('catalog.csv',[['task','soc','occupation','multiplicity']]+[(r['Task ID'],r['O*NET-SOC Code'],titles[r['O*NET-SOC Code']],counts[r['Task']])for r in tasks])
if __name__=='__main__':
 onet()
 for key in source:
  if '--short' in sys.argv and key=='claude_ai':continue
  reduce(key)
