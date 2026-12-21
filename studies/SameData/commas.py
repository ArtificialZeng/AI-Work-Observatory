"""Match tasks directly across O*NET releases, then test the published crosswalk."""
import io,zipfile,csv,hashlib,collections,json,sys,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
db={'20_1':'84595b87c4746f8bdff518e0e087eddb1239c12e2e850fe6366f0f5d76a4ac4a','27_2':'e5f89d41a7dcb4adf93622037a83ac93a8a1e73f2b34115e5b3de423681b843c'}
def read(k,url,digest):
 p=ROOT/k
 if not p.exists() and '--fetch' in sys.argv:
  b=urllib.request.urlopen(url,timeout=120).read()
  assert hashlib.sha256(b).hexdigest()==digest
  p.write_bytes(b)
 if not p.exists():sys.exit('Use python3 commas.py --fetch for the public source files.')
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==digest
 return b
def census():
 index=json.loads((ROOT/'provenance.json').read_text())
 def anth(k):
  v=index[k];return list(csv.DictReader(io.StringIO(read(k,v['url'],v['sha256']).decode('utf8'))))
 def onet(v):
  k='db_'+v+'_text.zip'
  z=zipfile.ZipFile(io.BytesIO(read(k,'https://www.onetcenter.org/dl_files/database/'+k,db[v])))
  return list(csv.DictReader(io.StringIO(z.read(k[:-4]+'/Task Statements.txt').decode('utf8')),delimiter='\t',quoting=csv.QUOTE_NONE))
 old_rows,new_rows=onet('20_1'),onet('27_2')
 old,new=[set(r['Task'] for r in g) for g in (old_rows,new_rows)]
 assert (len(old_rows),len(new_rows),len(old),len(new))==(19530,19265,18429,17992)
 # Match before looking at either score table. Allow exactly one ASCII comma insertion or deletion.
 def dropping(t):
  for j,ch in enumerate(t):
   if ch==',':yield t[:j]+t[j+1:]
 index_old=collections.defaultdict(set)
 for t in old:
  for u in dropping(t):index_old[u].add(t)
 candidates={t:index_old.get(t,set())|(set(dropping(t))&old) for t in new-old}
 candidates={k:v for k,v in candidates.items() if v}
 assert len(candidates)==683 and all(len(v)==1 for v in candidates.values())
 tables=[anth('2026_'+v+'_task_penetration.csv') for v in ['03','12']]
 scores=[]
 for a in tables:
  d=collections.defaultdict(set)
  for r in a:d[r['task']].add(r['penetration'])
  assert set(d)==new and len(a)==17998 and all(len(v)==1 for v in d.values())
  scores.append({t:float(next(iter(v))) for t,v in d.items()})
 x,y=scores
 newly={k for k in new if x[k]==0<y[k]}
 # Independent of how closest matching or semantic similarity may be computed.
 forward=collections.defaultdict(list)
 source={(r['O*NET-SOC Code'],r['Task ID']):r['Task'] for r in old_rows}
 links=anth('2026_12_task_matches.csv')
 assert len(links)==len(source)
 for j,r in enumerate(links,2):
  assert source[r['onetsoc_code_20_1'],r['task_id_20_1']]==r['task_20_1']
  if r['task_27_2']:forward[r['task_27_2']].append((j,r))
 def confirmed(t):
  return bool(forward[t]) and all(r['match']=='punctuation' and r['task_20_1'] in candidates[t] for _,r in forward[t])
 agreed={k for k in candidates if confirmed(k)}
 focus=newly&agreed
 solo={k for k in focus if len(forward[k])==1 and ';' not in forward[k][0][1]['onetsoc_code_27_2']}
 assert (len(newly),len(candidates.keys()&newly),len(focus),len(solo))==(164,66,65,61)
 assert sum(y[k]==1 for k in focus)==5
 assert sum(x[k]==y[k]==0 for k in candidates)==612
 assert sum(x[k]>0 for k in candidates)==5
 assert sum(len(k)>len(next(iter(candidates[k]))) for k in focus)==63
 result=[]
 for k in sorted(candidates):
  f=forward[k]
  result.append([next(iter(candidates[k])),k,str(x[k]),str(y[k]),int(k in newly),int(k in agreed),int(k in solo),' '.join(str(n) for n,_ in f)])
 return result
if __name__=='__main__':
 if not __debug__:sys.exit('Enable assertions')
 path=ROOT/'comma_pairs.csv'
 if '--build' in sys.argv:
  with path.open('w',newline='',encoding='utf8') as f:
   w=csv.writer(f);w.writerow(['older_text','newer_text','march','december','newly_positive','all_links_support','one_link_and_one_target_new_positive','crosswalk_record_numbers']);w.writerows(census())
 if '--fetch' in sys.argv or '--build' in sys.argv:
  with path.open(encoding='utf8',newline='') as f:assert [list(map(str,r)) for r in census()]==list(csv.reader(f))[1:]
 with path.open(encoding='utf8',newline='') as f:records=list(csv.reader(f))[1:]
 assert len(records)==len({r[1] for r in records})==683
 for a,b,u,v,w,*_ in records:
  shorter,longer=sorted([a,b],key=len)
  i=next((j for j,(x,y)in enumerate(zip(shorter,longer))if x!=y),len(shorter))
  assert longer==shorter[:i]+','+shorter[i:] and int(w)==int(float(u)==0<float(v))
 assert sum(int(r[4]) for r in records)==66
 assert sum(int(r[4])*int(r[5]) for r in records)==65
 assert sum(int(r[6]) for r in records)==61
 print('683 one-comma pairs, 66 new positive scores, 65 supported by all crosswalk links, 61 after strict single-link filter.')
