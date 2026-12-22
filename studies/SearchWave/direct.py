"""Optional independent extract and count from the pinned 1.8 GiB CSV. Requires duckdb."""
from pathlib import Path
import sys,json,hashlib,duckdb
raw=Path(sys.argv[1])
meta=json.load(open('manifest.json'))['files']['claude_ai.csv']
with raw.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==meta['sha256']
c=duckdb.connect()
c.execute("set threads=5")
c.execute("""create table v as select substr(date_start,1,7) as m,geo_id as g,node_external_id as task,cast(value as decimal(10,2))*100 as bp from read_csv(?,header=true,all_varchar=true)
where geo_level in ('country','global') and hierarchy_level='0' and metric_id='pct' and category_name='onet'""",[str(raw)])
assert c.execute("select count(*) from v").fetchone()[0]==667381
c.execute("create table e as select month as m,place as g,task,bp::integer as bp from read_csv('full.csv.gz',header=true,all_varchar=true)")
assert c.execute("select count(*) from ((from v except all from e) union all (from e except all from v))").fetchone()[0]==0
c.execute("""create table t as with z as (select m, g, max(bp) filter(where task='16221') as search_share, max(bp) filter(where task!='16221') as other from v where g!='GLOBAL' group by m,g)
select m,count(*) as n, count(*) filter(where search_share>=other) as firsts, count(*) filter(where search_share>other) as outright, count(*) filter(where search_share>=other+100) as margin from z group by m""")
assert c.execute("select n,firsts,outright from t where m='2026-06'").fetchone()==(120,119,113)
assert c.execute("select m from t order by firsts/n desc limit 1").fetchone()==('2026-06',)
print(c.execute("select * from t where m>='2026-01' order by m").fetchall())
