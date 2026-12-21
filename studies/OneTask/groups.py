"""Compare each published major group's share with its largest unambiguous task."""
from audit import *
titles={}
for k in source:
 for r in rows(k+'_details.csv'):
  if r['category']=='major':
   assert titles.setdefault(r['id'],r['label'])==r['label']
def table(k,m,cat):return global_data[k,m,cat]
recs=[]
for (k,m,cat),groups in sorted(global_data.items()):
 if cat!='major':continue
 occ=table(k,m,'soc_occupation');tasks=table(k,m,'onet')
 for g,v in sorted(groups.items()):
  ties=sorted([(s,t)for t,s in tasks.items() if catalog[t]['soc'][:2]==g and catalog[t]['multiplicity']=='1'],reverse=True)
  val,t=ties[0]if ties else(None,None)
  code=catalog[t]['soc']if t else None
  reported=occ.get(code)
  # Two separate checks: hierarchy and rounding. A high share is descriptive.
  consistent=t!=None and reported!=None and reported+1>=val and v+1>=reported
  hit=consistent and v>0 and (2*val-1)*2>=(2*v+1)
  recs.append(dict(channel=k,month=m,group=g,name=titles[g],share=v,unique_task=t,task_bp=val,occupation=code,
    occupation_bp=reported,consistent=consistent,at_least_half=hit,group_at_least_1pct=v>=100))
emit('groups.csv',recs)
for k in source:
 r=[i for i in recs if i['channel']==k]
 print(k, len(r),sum(i['at_least_half']for i in r),sum(i['at_least_half']and i['group_at_least_1pct']for i in r))
 print(collections.Counter(i['group'] for i in r if i['at_least_half']))
 print('Oct',[(i['name'],i['share'],i['unique_task'],i['task_bp'])for i in r if i['month']=='2026-10'and i['at_least_half']])
print('inquiries',[(i['channel'],i['month'],i['share'],i['task_bp'])for i in recs if i['group']=='39' and i['channel']=='1p_api'])
print('inconsistent',sum(not r['consistent'] for r in recs),'missing',sum(r['unique_task']is None for r in recs))
print('missing groups',[(k,m,sorted(set(titles)-set(g)))for (k,m,n),g in global_data.items()if n=='major' and len(g)<22])
assert len(titles)==22
assert len(recs)==988
assert all(r['largest_task']=='4466' and abs(r['attendants']-r['customer_inquiries'])<=2 and r['attendants']<r['three_labels'] for r in records)
assert sum(r['attendants']>r['software_developers']for r in records if r['channel']=='claude_ai')==11
assert all((r['channel']=='1p_api')==(r['attendants']>r['software_developers']) for r in records if r['channel']!='claude_ai')
