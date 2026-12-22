from pathlib import Path
import csv,json
r=list(csv.DictReader(open('monthly.csv')))
Path('SearchWave.html').write_text(Path('view.html').read_text().replace('/*DATA*/',json.dumps(r)))
