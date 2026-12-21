"""Conditional shares from public October v1.0 Claude Code rows. Optional argument is the original file."""
import sys,csv,json,hashlib
from pathlib import Path
from collections import defaultdict
from decimal import Decimal as D
data=defaultdict(dict)
rows=list(csv.reader(open('debug_inputs.csv')))[1:]
if len(sys.argv)>1:
 p=Path(sys.argv[1])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.load(open('manifest.json'))['files']['claude_code.csv']['sha256']
 with open(p)as fp:
  check=[[str(i),r['date_start'][:7],r['node_external_id'],r['metric_id'],r['value']] for i,r in enumerate(csv.DictReader(fp),2) if r['geo_id']=='GLOBAL'and r['category_name']in ['overall','soc_occupation'] and r['node_external_id']in ['-','15-1251.00','15-1252.00','15-1253.00','15'] and r['metric_id']in ['pct','artifact_code_fix_or_debug_pct']]
 assert check==rows
for i,m,k,t,v in rows:
 assert (k,t)not in data[m]
 data[m][k,t]=D(v)
assert len(data)==7
key='artifact_code_fix_or_debug_pct'
for (m,g),x in zip(sorted(data.items()),[7.099,7.017,7.479,6.736,6.183,5.362,5.826]):
 def share(k):return g[k,'pct']*g[k,key]/g['-',key]
 dev=share('15-1252.00')
 assert round(float(dev),3)==x
 print(m,*[round(t,3)for t in (dev,dev+share('15-1251.00')+share('15-1253.00'),share('15'))])
