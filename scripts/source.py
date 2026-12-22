"""Compare a supplied copy of the PMC PDF to the ledger. Emit aggregates only."""
import csv,sys,hashlib,subprocess,re,unicodedata
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
path=Path(sys.argv[1]).resolve()
assert hashlib.sha256(path.read_bytes()).hexdigest()=='ec6610b795905047ff3c551eca81fbcce8441b83093c83da09443209112f77fb'
text=unicodedata.normalize('NFKC',subprocess.check_output(['pdftotext','-layout',str(path),'-']).decode().replace('¼','=').replace('\x05','-'))
pages=text.split('\f')
assert len(pages)==9
rows=[]
for line in pages[2].splitlines():
    f=line.split()
    if len(f)>=9 and f[0].isdigit() and f[3].startswith('CI'):
        if f[4]=='No': f[4:8]=['unscanned','NA']
        rows.append(f[:8])
assert len(rows)==10
out=[]
for i,key in [(1,'implant_age_years'),(2,'enrollment_age_years'),(5,'distance_mm'),(6,'active'),(7,'maxima')]:
    x=[D(r[i]) for r in rows if r[i]!='NA']
    report=next(row['display'] for row in csv.DictReader(open('data/ledger.csv')) if row['B']=='BT0'+str(len(out)+1))
    out.append([key,len(x),sum(x),str(sum(x)/len(x)),min(x),max(x),report])
with open('results/sample.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('measure n total mean min max printed'.split()); w.writerows(out)
print(out)
print('Array totals',dict(Counter(r[3] for r in rows)))
print('Location totals',dict(Counter(r[4] for r in rows)))
print('Everyday maxima totals',dict(Counter(r[7] for r in rows)))
assert sum(int(r[6])==22 for r in rows)==6
s=' '.join((pages[3]+pages[4]).split())
means=re.findall(r'(\d+\.\d+)%,? \((\d+\.\d+) RAU\)',s)
assert means==[(r['percent'],r['RAU']) for r in sorted(csv.DictReader(open('data/means.csv')),key=lambda r:r['analysis'])]
for seq in ['F(2.1,18.4) = 77.41, p < 0.0001, gp2 = 0.89','F(1.7,15.4) = 112.8, p < 0.0001, gp2 = 0.93','p < 0.011','p = 0.004','p = 0.018','p < 0.02','p < 0.004','2.4, two-tailed p = 0.039, dCohen = 0.68','1.62, two-tailed p = 0.141, dCohen = 0.25','7200–12 600']:
    assert seq in s,seq
assert '7800 to 12 600' in pages[1]
assert 'r = -0.30' in pages[5] and 'r = -0.58' in pages[5]
print('PMC byte identity, Table 1 aggregates, 14 displayed mean pairs, omnibus, pairwise and rate strings and correlation signs checked.')
