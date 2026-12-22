from collections import defaultdict
from decimal import Decimal
import csv,itertools,math,datetime
def read(n):return csv.DictReader(open(n+'.csv'))
def save(n,h,rows):
 with open(n+'.csv','w',newline='')as f:
  w=csv.writer(f);w.writerow(h.split());w.writerows(rows)
z=defaultdict(dict)
for pid,fn in enumerate(['claude_ai','1p_api','claude_code']):
 for r in read(fn+'_shares'):
  if r['level']=='global' and r['category']=='onet'and '2026-04'<=r['month']<='2026-10':
   z[r['month'],pid][r['id']]=Decimal(r['share_pct'])
def opt(x,n):
 s=sorted(x,key=lambda k:(-x[k],k));v=x[s[n-1]]
 a={k for k in x if x[k]>v};b={k for k in x if x[k]==v}
 return set(s[:n]),a,b,n-len(a)
def extreme(choices):
 universe=set.intersection(*[a|b for d,a,b,n in choices])
 base=[(a&universe,b&universe,len(b-universe),n)for d,a,b,n in choices]
 ways=[]
 for a,b,c,n in base:
  ways.append([a|set(p)for j in range(max(0,n-c),min(n,len(b))+1)for p in itertools.combinations(b,j)])
 vals=[len(set.intersection(*v))for v in itertools.product(*ways)]
 return min(vals),max(vals)
out=[]
for k in [10,20,50]:
 for m in sorted({m for m,x in z}):
  d=[opt(z[m,x],k)for x in range(3)]
  for group,ix in zip(['claude_ai&1p_api','claude_ai&claude_code','1p_api&claude_code','ALL_3'],[(0,1),(0,2),(1,2),(0,1,2)]):
   a=[d[j]for j in ix];stable=set.intersection(*[q[0]for q in a]);lo,hi=extreme(a)
   out.append([k,m,group,len(stable),lo,hi])
print('overlap',len(out),[r for r in out if r[0]==10 and r[2]=='ALL_3']);save('task_overlap','k month group det lo hi',out)
