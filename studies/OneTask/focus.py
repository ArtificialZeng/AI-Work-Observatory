"""Pre-computed diagnostics, explicit comparison of all published fields and ranks."""
from groups import *
att='33-3012.00'
target='15261'
allcodes={k for k,r in catalog.items() if r['soc']==att}
assert len(allcodes)==27 and catalog[target]['multiplicity']=='1'
anchors={r['task']:r['text']for r in rows('anchor.csv')}
assert anchors[target]=='Use nondisciplinary tools and equipment, such as a computer.'
detail=collections.defaultdict(dict)
for t in rows('claude_code_details.csv'):
 k=t['month'],t['id']
 assert t['metric']not in detail[k]
 detail[k][t['metric']]=Decimal(t['value'])
 if t['id']==target:assert t['label']==anchors[target]
matches=[];focus=[]
for r in recs:
 if (r['group'],r['channel'])!=('33','claude_code'):continue
 m=r['month']
 assert (r['occupation'],r['unique_task'])==(att,target)
 assert allcodes&table('claude_code',m,'onet').keys()=={target}
 gt,job,task=r['share'],r['occupation_bp'],r['task_bp']
 assert gt>task==job and task==int(detail[m,target]['pct']*100)
 t,j=detail[m,target],detail[m,att]
 keys=sorted(t.keys()|j.keys())
 diff=0;maxdiff=Decimal(0)
 for key in keys:
  assert key in t and key in j
  delta=t[key]-j[key];diff+=int(delta!=0);maxdiff=max(maxdiff,abs(delta))
  matches.append(dict(month=m,metric=key,task=t[key],occupation=j[key],difference=delta))
 arts=sorted([(v,k)for k,v in t.items()if k.startswith('artifact_')],reverse=True)
 assert arts[0][1]=='artifact_config_or_infra_pct'
 others=[x for i,x in table('claude_code',m,'major').items()if i!='33']
 assert len(others)==21
 focus.append(dict(month=m,major_bp=gt,occupation_bp=job,task_bp=task,ratio_pct=round(task*100/gt,4),
    ratio_floor_pct=round((task-.5)*100/(gt+.5),4),residual_bp=gt-task,
    rank=1+sum(x>gt for x in others),rank_without=1+sum(x>gt-task for x in others),
    config_pct=float(arts[0][0]),same_fields=len(keys)-diff,n_fields=len(keys),max_delta=float(maxdiff)))
print('identical',sum(i['same_fields']for i in focus),len(matches),'max abs diff',max(i['max_delta']for i in focus))
emit('guard.csv',focus);emit('field_check.csv',matches)
assert [i['task_bp']for i in focus]==[185,149,171,161,163,137,156]
assert len(focus)==7 and min(i['ratio_floor_pct'] for i in focus)>86
# Tightened check for repeated major-group dominance, including absent month cells.
allpanels=[]
for k in source:
 ng=len([v for v in records if v['channel']==k])
 for g in sorted(titles):
  seq=[r for r in recs if r['channel']==k and r['group']==g]
  ids=collections.Counter(r['unique_task']for r in seq if r['at_least_half'])
  mode,size=ids.most_common(1)[0] if ids else (None,0)
  allpanels.append(dict(channel=k,group=g,name=titles[g],possible=ng,present=len(seq),hits=sum(ids.values()),
   most_frequent_qualifying_task=mode,its_hits=size,every_month=size==ng))
emit('panels.csv',allpanels)
print('consistent',[(r['channel'],r['group'],r['most_frequent_qualifying_task'],r['its_hits'])for r in allpanels if r['every_month']])
for k in source:
 r=[v for v in recs if v['channel']==k]
 print(k,sum(v['share']>=100 for v in r),sum(v['share']>=100 and v['at_least_half'] for v in r))
assert len(allpanels)==66 and sum(i['hits']for i in allpanels)==157
