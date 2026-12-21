"""Track identical task IDs from the first cumulative quarter-coverage month. Run from this folder with Python 3.10+."""
from pathlib import Path
from datetime import date,timedelta
from collections import defaultdict,Counter
import csv,statistics as st,calendar,bisect
if not __debug__:raise SystemExit("Run with assertions enabled.")
def rows(f):
 with open(f,newline='',encoding='utf-8-sig')as fp:return list(csv.DictReader(fp))
from decimal import Decimal
catalog={r['task']:r['soc'] for r in rows('catalog.csv')}
sizes=Counter(catalog.values())
obs=defaultdict(lambda:defaultdict(set))
for r in rows('claude_ai_shares.csv'):
    if r['level']=='global' and r['category']=='onet' and Decimal(r['share_pct'])>0:
        obs[r['month']][catalog[r['id']]].add(r['id'])
timeline=sorted(obs)
assert len(timeline)==31 and len(sizes)==923
cohort={}
for soc,n in sizes.items():
    need=(n+3)//4
    history=[obs[m][soc] for m in timeline]
    start=next((i for i in range(len(history)) if len(set.union(*history[:i+1]))>=need),None)
    if not start or start+6>len(history):continue
    sample=history[start:start+6]
    cohort[soc]=(min(map(len,sample))>=need,len(set.intersection(*sample))>=need)
    if cohort[soc]==(True,False):
        print('Task rotation',soc,timeline[start],need,list(map(len,sample)),len(set.intersection(*sample)))
print(len(cohort),Counter(cohort.values()))
assert len(cohort)==48 and Counter(cohort.values())=={(True,True):14,(True,False):1,(False,False):33}
assert cohort['11-3031.00']==(True,False)
