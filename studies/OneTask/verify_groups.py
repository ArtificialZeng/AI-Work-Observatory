"""Recalculate the major-group screen in SQLite directly from the long extracts."""
import csv,sqlite3
from pathlib import Path
root=Path(__file__).resolve().parent
def records(name):
 with open(root/name,newline='',encoding='utf8')as f:yield from csv.DictReader(f)
db=sqlite3.connect(':memory:')
db.executescript("""
create table mapping (id text primary key,code text,n integer);
create table data (src text, period text, kind text, code text, value integer, primary key(src,period,kind,code));
""")
db.executemany("insert into mapping values (?,?,?)",[(r['task'],r['soc'],r['multiplicity']) for r in records('catalog.csv')])
for k in ['claude_code','claude_ai','1p_api']:
 db.executemany("insert into data values (?,?,?,?,?)",((k,r['month'],r['category'],r['id'],int(round(float(r['share_pct'])*100)))for r in records(k+'_shares.csv')if r['level']=='global'))
query="""
with ranked as (
 select d.src,d.period,d.code as tid,d.value as tv,m.code as soc,substr(m.code,1,2) as g,
 row_number() over(partition by d.src,d.period,substr(m.code,1,2) order by d.value desc,d.code desc) as rn
 from data d join mapping m on d.code=m.id where d.kind='onet' and m.n=1
)
select r.src,r.period,r.g,r.tid,r.tv,r.soc,o.value,b.value,
case when (r.tv-0.5)>=(b.value+0.5)/2.0 and b.value>0 and r.tv<=o.value+1 and o.value<=b.value+1 then 1 else 0 end
from ranked r join data o on o.kind='soc_occupation' and o.src=r.src and o.period=r.period and o.code=r.soc
join data b on b.kind='major' and b.period=r.period and b.src=r.src and b.code=r.g where rn=1
"""
res=sorted(db.execute(query))
expected=sorted((r['channel'],r['month'],r['group'],r['unique_task'],int(r['task_bp']),r['occupation'],int(r['occupation_bp']),int(r['share']),int(r['at_least_half']=='True'))for r in records('groups.csv'))
assert res==expected and len(res)==988
above=sum(q[-1] for q in res);large=[q for q in res if q[7]>=100]
assert above==157 and len(large)==593 and sum(q[-1]for q in large)==69
print('SQL agrees for all 988 published cells, including 157 hits and 69 of 593 at 1% or higher.')
