"""Rebuild the information-search audit from the included CC BY table."""
import csv,gzip,json,statistics,collections,itertools
from pathlib import Path
table=collections.defaultdict(dict)
for m,g,t,a in itertools.islice(csv.reader(gzip.open('full.csv.gz','rt')),1,None):
    assert t not in table[m,g]
    table[m,g][t]=int(a)
months=sorted(m for m,g in table if g=='GLOBAL')
areas={m:sorted(g for j,g in table if j==m and g!='GLOBAL')for m in months}
fixed=sorted(set.intersection(*[set(areas[m]) for m in months[-10:]]))
pair=sorted(set(areas['2026-01'])&set(areas['2026-06']))
key='16221'
def lead(d):
    s=d.get(key)
    a=max(b for k,b in d.items()if k!=key)
    return (s-a if s is not None else None)
def summary(m,codes):
    D=[table[m,c]for c in codes]
    dif=[lead(d)for d in D if key in d]
    return [len(D),len(dif),sum(x>=0 for x in dif),sum(x>0 for x in dif),sum(x>=50 for x in dif),sum(x>=100 for x in dif)]
def champions(m):
    c=collections.Counter()
    for g in areas[m]:
        d=table[m,g];hi=max(d.values())
        c.update(k for k,x in d.items() if x==hi)
    return c.most_common(1)[0]
monthly=[];detail=[]
for m in months:
    g=table[m,'GLOBAL']
    assert min(len(table[m,c])for c in areas[m])>=2
    monthly.append([m,g.get(key),*summary(m,areas[m]),*champions(m),*(summary(m,fixed)if m>='2026'else [None]*6),*summary(m,[c for c in areas[m]if len(table[m,c])>=100])])
    for c in areas[m]:
        d=table[m,c]
        detail.append([m,c,len(d),d.get(key),max(x for k,x in d.items()if k!=key),lead(d)])
def save(f,fields,data):
    with open(f+'.csv','w',newline='')as p:
        w=csv.writer(p,lineterminator='\n');w.writerow(fields.split());w.writerows(data)
cols='n observed first solo plus50 plus100'.split()
save('monthly','month global_bp '+' '.join(cols)+' modal_id modal_first '+' '.join(p+x for p in ['fixed_','large_'] for x in cols),monthly)
save('area_month','month area ids task_bp max_other_bp margin_bp',detail)
assert max(monthly,key=lambda r:r[9]/r[2])[0]=='2026-06'
assert monthly[-5][2:8]==[120,120,119,113,102,78],monthly[-5]
assert sum(len(u)for u in table.values())==667381
p=[lead(table['2026-01',c])for c in pair]
q=[lead(table['2026-06',c])for c in pair]
print('shared January and June',len(p),sum(v==None for v in p),sum(v is not None and v>=0 for v in p),sum(v>=0 for v in q))
print('highest monthly geographic agreement',sorted(((round(r[9]/r[2],3),r[0],r[8],r[9])for r in monthly),reverse=True)[:4])
print('June',monthly[-5])
