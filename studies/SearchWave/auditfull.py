from pathlib import Path
from collections import defaultdict,Counter
from statistics import mean,median
from math import comb
import csv,gzip,os
os.chdir(Path(__file__).resolve().parent)
table=defaultdict(dict)
for m,g,t,bp in list(csv.reader(gzip.open('full.csv.gz','rt')))[1:]:
 assert t not in table[m,g]
 table[m,g][t]=int(bp)
M=sorted(m for m,g in table if g=='GLOBAL')
assert len(M)==31
def best(d,keys=None):
 keys=d.keys()if keys is None else keys
 mx=max(d[k]for k in keys)
 return {k for k in keys if d[k]==mx}
def prob(a,b):return len(a&b)/len(a)/len(b)
local=[]
for (m,c),v in table.items():
 if c=='GLOBAL' or not max(v.values()):continue
 g=table[m,'GLOBAL']
 a=best(v);b=best(g)
 j=v.keys()&g.keys();x=best(v,j);y=best(g,j)
 base=1-comb(len(j)-len(y),len(x))/comb(len(j),len(x))
 top=next(iter(b))if len(b)==1 else 'tie'
 local.append([m,c,len(v),len(j),len(a),top,int(bool(a&b)),prob(a,b),int(bool(b&v.keys())),int(bool(y&x)),base,sum(v.values())])
print(len(table)-31,len(local),len({r[1]for r in local}),median(r[2]for r in local),median(r[-1]for r in local))
with open('leaders.csv','w')as f:
 w=csv.writer(f);w.writerow('month country size common ties global hit fractional visible restricted expected sum_bp'.split());w.writerows(local)
for label,Z in [('all',local),('pre',[r for r in local if r[0]<'2026']),('2026',[r for r in local if r[0]>='2026']),('common2',[r for r in local if r[3]>=2]),('min3',[r for r in local if r[2]>=3]),('min100',[r for r in local if r[2]>=100])]:
 def avg(k):return mean(mean(r[k]for r in Z if r[1]==c) for c in {r[1] for r in Z})
 print(label,len(Z),sum(r[6]for r in Z),sum(r[9]for r in Z),[round(mean(r[k]for r in Z),5)for k in range(6,11)],[round(avg(k),5)for k in (6,9,10)])
shift=[]
for m,c,*_ in local:
 if m==M[0]:continue
 old=M[M.index(m)-1]
 if (old,c)not in table:continue
 L=[table[k]for k in [(m,c),(old,c),(m,'GLOBAL'),(old,'GLOBAL')]]
 K=set.intersection(*[set(d)for d in L])
 if len(K)<3 or not all(max(d[x]for x in K)for d in L):continue
 a,b,u,v=[best(d,K)for d in L]
 shift.append([m,c,len(K),*[prob(a,z)for z in [b,u,v]]])
C={r[1] for r in shift}
print('shift',len(shift),len(C),*[round(mean(r[k]for r in shift),6)for k in (3,4,5)],*[round(mean(mean(r[k]for r in shift if r[1]==c) for c in C),6)for k in (3,4,5)])
with open('persist.csv','w')as f:
 w=csv.writer(f);w.writerow('month country common prev_local now_global prev_global'.split());w.writerows(shift)
for m in M[-10:]:
 zr=[r for r in local if r[0]==m and r[2]>=3];print(m,zr[0][5],len(zr),sum(r[6]for r in zr))
