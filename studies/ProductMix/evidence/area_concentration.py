import csv,datetime as dt,collections as co,statistics as st,decimal as dc
def rr(n):return csv.DictReader(open(n+'.csv'))
def save(f,h,v):
 with open(f+'.csv','w')as stream:
  w=csv.writer(stream);w.writerow(h.split());w.writerows(v)
u=co.defaultdict(dict)
for r in rr('claude_ai_shares'):
 if r['level']=='country'and r['category']=='weight'and r['id']=='usage_pct':
  assert r['geography'] not in u[r['month']]
  u[r['month']][r['geography']]=float(r['share_pct'])
months=sorted(u);both=months[:6]+months[-6:];fixed=set.intersection(*(set(u[m])for m in both))
def weights(x):
 v=sorted(x.values(),reverse=True);s=sum(v);return [len(v),round(s,6),*[round(sum(v[:j])/s,7)for j in (1,3,10)]]
a=[[m,*weights(u[m]),*weights({k:u[m][k]for k in fixed})]for m in both]
for j in [0,6]:print('ai',j,[round(st.mean(k),6)for k in list(zip(*a[j:j+6]))[1:]])
save('area_concentration','month n sum top1 top3 top10 nfix fixedsum fixed1 fixed3 fixed10',a)
