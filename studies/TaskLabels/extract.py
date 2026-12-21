import csv,io,zipfile,hashlib,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
src=root.parent/'labor'
spec={'1p_api':'62197f003e001945ad130c2f26f5e07f3fda45ff41644df91444b04fd524a19f','claude_ai':'f974b358bce0e5a8417510c61da4342234cd0de9d9d0b62acf4c6dbcf8ec7b68','onet':'b5479271931796b838f7173dc0f673a9ec961b7833ac87168fd11e92e7453741'}
def raw(k):
 file='db_30_2_text.zip' if k=='onet' else f'june_{k}.csv'
 url='https://www.onetcenter.org/dl_files/database/'+file if k=='onet' else f'https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/release_2026_06_26/data/aei_{k}_2026-06-26.csv'
 b=subprocess.check_output(['curl','-fsSL','--retry','2','--retry-all-errors','--max-time','180',url]) if '--fetch' in sys.argv else (src/file).read_bytes()
 assert hashlib.sha256(b).hexdigest()==spec[k],k
 return b
def emit(name,rows):
 f=io.StringIO(newline='');csv.writer(f,lineterminator='\n').writerows(rows)
 path=root/name
 if '--build'in sys.argv:path.write_bytes(f.getvalue().encode())
 assert path.read_bytes()==f.getvalue().encode()
if __name__=='__main__':
 z=zipfile.ZipFile(io.BytesIO(raw('onet')))
 t=list(csv.DictReader(io.StringIO(z.read('db_30_2_text/Task Statements.txt').decode()),delimiter='\t',quoting=csv.QUOTE_NONE))
 a={r['Task ID']:(r['O*NET-SOC Code'],r['Task']) for r in t}
 assert len(a)==len(t)
 emit('keys.csv',[['id','subcode','task']]+[[i,*v]for i,v in sorted(a.items())])
 rows=[['channel','source_record','period','category','id','label','pct']]
 for k in ['1p_api','claude_ai']:
  f=io.TextIOWrapper(io.BytesIO(raw(k)),encoding='utf8',newline='')
  for i,r in enumerate(csv.reader(f),1):
   start,end,geo,level,cat,h,metric,value,label,ident=r
   if (geo,level,h,metric)!=('GLOBAL','global','0','pct') or cat not in ('onet','soc_occupation'):continue
   rows.append([k,i,start[:7],cat,ident,label,value])
 emit('global.csv',rows)
 print(len(a),len(rows)-1)
