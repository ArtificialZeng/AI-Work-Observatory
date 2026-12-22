"""A local leaderboard comparison. No behavioral or causal attribution."""
import csv,statistics
r=list(csv.DictReader(open('area_month.csv')))
s={x['area']:x for x in r if x['month']=='2026-01'}
j={x['area']:x for x in r if x['month']=='2026-06'}
match=[]
for code in sorted(s.keys()&j.keys()):
 a,b=s[code],j[code]
 x,y=[int(t['task_bp'])for t in (a,b)]
 z,w=[int(t['max_other_bp'])for t in (a,b)]
 match.append([code,int(a['ids']),int(b['ids']),x,z,y,w,x<z and y>=w,y>=z,x>=w,y-x,z-w,(y-w)-(x-z)])
assert len(match)==116
for subset in [match,[v for v in match if min(v[1:3])>=100]]:
 a=[x for x in subset if x[7]]
 print('common',len(subset),'new leaders',len(a),'if old competitor',sum(x[8]for x in a),'if old search',sum(x[9]for x in a),'own improved',sum(x[10]>0 for x in a),'both',sum(x[8]and x[9]for x in a),'averages',*[round(statistics.mean(x[i]for x in a),3)for i in (10,11,12)])
 assert all(q[10]+q[11]==q[12]for q in a)
with open('changes.csv','w',newline='')as out:
 w=csv.writer(out,lineterminator='\n');w.writerow('area jan_labels jun_labels jan_search jan_opponent jun_search jun_opponent new_lead june_search_beats_jan_best_other jan_search_beats_june_best_other search_gain other_drop margin_change'.split());w.writerows(match)
