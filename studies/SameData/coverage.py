"""Compute task coverage by exact O*NET subcode, then by six-digit SOC prefix."""
import csv,io,json,hashlib,collections,zipfile
from commas import ROOT,db,read
from decimal import Decimal
p=json.loads((ROOT/'provenance.json').read_text())
def get(name):
 f=p[name]
 return list(csv.DictReader(io.StringIO(read(name,f['url'],f['sha256']).decode())))
def onet(v,name):
 k='db_'+v+'_text.zip'
 z=zipfile.ZipFile(io.BytesIO(read(k,'https://www.onetcenter.org/dl_files/database/'+k,db[v])))
 return list(csv.DictReader(io.StringIO(z.read(k[:-4]+'/'+name+'.txt').decode()),delimiter='\t',quoting=csv.QUOTE_NONE))
title={r['O*NET-SOC Code']:r['Title'] for r in onet('27_2','Occupation Data')}
task=collections.defaultdict(set)
for r in onet('27_2','Task Statements'):task[r['O*NET-SOC Code']].add(r['Task'])
incoming={r['task_27_2'] for r in get('2026_12_task_matches.csv')if r['task_27_2']}
original={r['Task'] for r in onet('20_1','Task Statements')}
scores={}
for m in ('03','12'):
  rows=get('2026_'+m+'_task_penetration.csv')
  scores[m]={r['task']:Decimal(r['penetration'])for r in rows}
  assert all(scores[m][r['task']]==Decimal(r['penetration']) for r in rows)
  assert set(scores[m])==set.union(*task.values())
jobs={r['occ_code']:int(r['jobs_2025'])for r in csv.DictReader((ROOT/'nem2025.csv').open())}
def expo(m):
 return {r['occ_code']:Decimal(r['observed_exposure'])for r in get('2026_'+m+'_job_exposure.csv')}
a,b=map(expo,['03','12'])
assert a.keys()==b.keys()
def counts(names):
 return (len(names),len(names&original),len(names&incoming),*[sum(scores[m][t]>0 for t in names)for m in ('03','12')])
table=[]
for k in sorted(task):
 code=k[:7]
 if code in b:table.append((k,title[k],*counts(task[k]),a[code],b[code]))
for r in table:
 if r[0].startswith('15-2051') or not r[4] and r[8]>0:print(r)
print('unlinked subcodes',sum(row[4]==0 for row in table))
print('positive tasks without links',sum(v>0 and t not in incoming for t,v in scores['12'].items()))
def att(k):return set.union(set(),*[v for code,v in task.items()if code[:7]==k])
prefixes={k:counts(att(k))for k in b}
for m,ex,link in [('03',a,1),('12',b,2)]:
 for typ,g in [('all zero',{k for k,v in ex.items()if not v}),('no task',{k for k,v in ex.items() if not v and not prefixes[k][0]}),('no link',{k for k,v in ex.items() if not v and prefixes[k][0] and not prefixes[k][link]}),('has positive',{k for k,v in ex.items() if not v and prefixes[k][link+2]}),('nonzero unmatched',{k for k,v in ex.items() if v and not prefixes[k][link]})]:
  print(m,typ,len(g),sum(jobs.get(k,0)for k in g),sorted(g)[:6])
print('15-2051',prefixes['15-2051'])
with (ROOT/'subcodes.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['subcode','title','n','exact_text','linked','positive_march','positive_dec','SOC_march','SOC_dec']);w.writerows(table)
assert len(b)==756 and sum(not v for v in b.values())==391
assert all(prefixes[k][2]>0 for k in b)
assert sum(not b[k] and prefixes[k][4]>0 for k in b)==50
assert sum(1 for r in table if not r[4])==5
assert [r[2:7] for r in table if r[0]=='15-2051.00']==[(16,0,0,1,1)]
orphans=sorted(k for k,v in scores['12'].items() if v>0 and k not in incoming)
assert len(orphans)==34 and sum(scores['12'][k]==Decimal('0.7241') for k in orphans)==33
assert sum(v==Decimal('0.7241') for v in scores['12'].values())==102
assert len({v.lower()for v in incoming}&{v.lower() for v in orphans})==1
with (ROOT/'unlinked.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['target_task','onet_subcodes','march','december','has_link_if_lowercased'])
 folded={t.lower()for t in incoming}
 for t in orphans:w.writerow([t,'|'.join(sorted(k for k,names in task.items()if t in names)),scores['03'][t],scores['12'][t],int(t.lower() in folded)])
with (ROOT/'soc_coverage.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['soc','tasks','old_literal','linked','positive_march','positive_december','march','december'])
 for k in sorted(b):w.writerow([k,*prefixes[k],a[k],b[k]])
