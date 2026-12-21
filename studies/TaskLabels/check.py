"""Compare shares within each of four published tables, without inferring the jobs of users."""
import collections,csv,io,json,sys,sqlite3
from pathlib import Path
from decimal import Decimal
root=Path(__file__).resolve().parent
def load(name):
 with (root/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
keys=load('keys.csv')
byid={r['id']:r for r in keys}
freq=collections.Counter(r['task'] for r in keys)
assert len(byid)==len(keys)==18796
obs=load('global.csv')
assert len(obs)==12168
q=sqlite3.connect(':memory:')
q.execute('create table scores (channel,period,cat,id,v integer,primary key(channel,period,cat,id))')
q.execute('create table keys (id primary key, code)')
q.executemany('insert into keys values(?,?)',[(r['id'],r['subcode'])for r in keys])
g=collections.defaultdict(dict)
for r in obs:
 k=r['id'];cat=r['category'];v=Decimal(r['pct'])*100
 assert v==int(v) and v>=0
 if cat=='onet':assert byid[k]['task']==r['label']
 q.execute('insert into scores values(?,?,?,?,?)',(r['channel'],r['period'],cat,k,int(v)))
 g[r['channel'],r['period'],cat][k]=(int(v),r['label'])
def save(name,b):
 dest=root/name
 if '--build' in sys.argv:dest.write_bytes(b)
 assert dest.read_bytes()==b,name
data=[];summary=[]
for c,y in sorted(set((k[0],k[1])for k in g)):
 occ=g[c,y,'soc_occupation'];task=g[c,y,'onet']
 byjob=collections.defaultdict(list)
 for k,(v,label) in task.items():byjob[byid[k]['subcode']].append((v,k))
 rank=lambda x:1+sum(v>x for v,_ in occ.values())
 ss=[]
 for code,(s,name) in sorted(occ.items(),key=lambda r:(-r[1][0],r[0])):
  pairs=byjob[code]
  a,i=max(pairs,default=(None,None));total=sum(v for v,k in pairs)
  info=byid[i]['task'] if i else ''
  row=dict(channel=c,month=y,code=code,label=name,rank=rank(s),share_bp=s,task_id=i,largest_bp=a,task=info,text_unique=(freq[info]==1 if i else None),published_tasks=len(pairs),sum_bp=total if pairs else None)
  # 0.5 basis point rounding allowance on both values. Fail closed when task exceeds occupation by >1 bp.
  row['half_or_more']=bool(a is not None and s>0 and a<=s+1 and 2*(a-0.5)>=s+0.5)
  row['nine_tenths']=bool(a is not None and s>0 and a<=s+1 and 10*(a-0.5)>=9*(s+0.5))
  ss.append(row)
 sql=q.execute("""select a.id,a.v,rank() over(order by a.v desc),b.mx,b.tot from scores a left join
 (select code,max(v) mx,sum(v) tot from scores t join keys on t.id=keys.id
 where channel=? and period=? and cat='onet' group by code) b on a.id=b.code
 where a.channel=? and a.period=? and a.cat='soc_occupation' order by a.v desc,a.id""",(c,y,c,y)).fetchall()
 assert sql==[(r['code'],r['share_bp'],r['rank'],r['largest_bp'],r['sum_bp'])for r in ss]
 def count(n):
  top=[r for r in ss if r['rank']<=n]
  return [len(top),sum(r['half_or_more']for r in top),sum(r['nine_tenths']for r in top),sum(r['half_or_more'] and r['text_unique']for r in top),sum(r['largest_bp']is None or r['largest_bp']>r['share_bp']+1 for r in top)]
 cuts={str(n):count(n)for n in [20,50,100]}
 summary.append(dict(channel=c,month=y,n=len(occ),nt=len(task),cuts=cuts))
 print(c,y,len(occ),len(task),cuts)
 print([(r['code'],r['rank'],r['share_bp'],r['largest_bp'],r['task_id'],r['sum_bp']) for r in ss if r['code'] in ('39-3093.00','15-1252.00','51-8021.00')])
 data.extend(ss)
out=io.StringIO(newline='')
writer=csv.DictWriter(out,fieldnames=list(data[0]),lineterminator='\n')
writer.writeheader();writer.writerows(data)
save('comparison.csv',out.getvalue().encode())
save('summary.json',(json.dumps(summary,indent=2)+'\n').encode())
