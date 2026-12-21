"""Compare an individual published task to other individual tasks, with entire available time series."""
from reduce import csv,output
from collections import defaultdict
from decimal import Decimal
c={r['task']:r['soc']for r in csv.DictReader(open('catalog.csv'))}
data=defaultdict(dict)
for r in csv.DictReader(open('claude_code_shares.csv')):
 if r['category']=='onet' and r['level']=='global':
  assert r['id'] not in data[r['month']]
  data[r['month']][r['id']]=int(Decimal(r['share_pct'])*100)
rows=[['month','published_ids','rank','ids_at_value','task_15261_bp','developer_id','developer_bp','programmer_id','programmer_bp','qa_id','qa_bp','above_both']]
for m,t in sorted(data.items()):
 v=t['15261']
 row=[m,len(t),1+sum(x>v for x in t.values()),sum(x==v for x in t.values()),v]
 for code in ('15-1252.00','15-1251.00','15-1253.00'):
  val,k=max((x,k)for k,x in t.items()if c[k]==code)
  row.extend([k,val])
 row.append(v>max(row[6],row[8])+1)
 assert v<row[10]
 rows.append(row)
assert len(rows)==8 and [r[0]for r in rows[1:]if r[-1]]==['2026-10']
assert rows[-1][1:]==[2461,9,1,156,'21670',134,'1270',131,'14642',380,True]
output('taskrank.csv',rows)
print('October',rows[-1])
