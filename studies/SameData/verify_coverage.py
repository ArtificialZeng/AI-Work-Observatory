"""Check public SOC links and unlinked text totals in the frozen audit tables."""
import io,sys,csv,subprocess,hashlib
from pathlib import Path
from decimal import Decimal
root=Path(__file__).resolve().parent
names=['subcodes.csv','soc_coverage.csv','unlinked.csv']
if '--fetch' in sys.argv:
 before=[(root/k).read_bytes() for k in names]
 subprocess.run([sys.executable,'coverage.py','--fetch'],cwd=root,check=True)
 assert before==[(root/k).read_bytes() for k in names]
def read(k):
 with (root/k).open(newline='',encoding='utf8')as f:return list(csv.DictReader(f))
jobs={r['occ_code']:Decimal(r['observed_exposure']) for r in read('2026_12_job_exposure.csv')}
table,groups,u=map(read,names)
assert len(groups)==len(jobs)==756 and all(Decimal(g['december'])==jobs[g['soc']]for g in groups)
assert all(int(g['linked'])>0 for g in groups)
zero=[g for g in groups if not jobs[g['soc']]]
assert len(zero)==391 and sum(int(g['positive_december'])>0 for g in zero)==50
assert [r['subcode']for r in table if int(r['linked'])==0]==['15-1299.04','15-1299.05','15-1299.06','15-1299.07','15-2051.00']
assert len({r['target_task']for r in u})==len(u)==34
assert sum(Decimal(r['december'])==Decimal('0.7241') for r in u)==33
assert sum(int(r['has_link_if_lowercased'])for r in u)==1
row,=[g for g in groups if g['soc']=='15-2051']
assert (row['tasks'],row['linked'],row['december'])==('54','38','0.4605')
print('Checked 756 groups, 391 zero scores, 5 subcodes with no literal incoming text, 34 positive unlinked texts.')
