"""Standard-library consistency checks. Does not require the original paper or a compiler."""
from pathlib import Path
from decimal import Decimal as D
import sys,os,subprocess,csv,hashlib,re,json,math,tempfile,shutil,struct,zlib,itertools
if not __debug__: raise SystemExit('Run without optimization.')
os.chdir(Path(__file__).resolve().parent)
def read(p):return Path(p).read_text()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def table(p):
    with open(p) as f:
        rows=list(csv.DictReader(f,delimiter='\t' if p.endswith('tsv') else ','))
        assert rows and all(None not in r and None not in r.values() for r in rows),p
        return rows
def files():
    return sorted(str(p) for p in Path('.').rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and str(p)!='SHA256SUMS')
def manifest():
    assert read('SHA256SUMS')==''.join(f'{sha(p)}  {p}\n' for p in files()),'Manifest difference'
def png(path):
    data=Path(path).read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    i=8; payload=b''
    while i<len(data):
        n,kind=struct.unpack('>I4s',data[i:i+8]);chunk=data[i+8:i+8+n]
        assert zlib.crc32(kind+chunk)==int.from_bytes(data[i+8+n:i+12+n]),'PNG CRC'
        if kind==b'IHDR':assert int.from_bytes(chunk[:4])==1920
        if kind==b'IDAT':payload+=chunk
        i+=12+n
    assert kind==b'IEND' and len(zlib.decompress(payload))>1000000
def checks():
    assert sha('PROTOCOL.md')==read('logs/protocol.sha256').split()[0]
    # Regenerate the source ledger and every contrast away from the working tree.
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp);(t/'data').mkdir();(t/'results').mkdir()
        for p in ('data/alpha.csv','data/extraction_B.tsv'):shutil.copyfile(p,t/p)
        subprocess.run([sys.executable,str(Path('scripts/reconcile.py').resolve())],cwd=t,check=True,stdout=subprocess.DEVNULL)
        for p in ('data/means.csv','data/ledger.csv','results/contrasts.csv'):
            assert Path(p).read_bytes()==(t/p).read_bytes(),p
    assert len(table('data/prior.csv'))==558
    for name in files():
        assert not Path(name).is_symlink()
        if name.endswith('.png'):
            png(name)
            continue
        s=read(name)
        if name.endswith(('.csv','.tsv')): table(name)
        assert not re.search(r'[/]home/[^ /]+/|[/]Users/[^ /]+/|gh[pousr]_[A-Za-z0-9]{24,}|github_pat_[A-Za-z0-9_]{30,}|[\uac00-\ud7a3]',s),name
        if name.endswith('.md'):
            for link in re.findall(r'\]\(([^ )\n]+)\)',s):
                if not link.startswith(('https://','http://','#')):
                    assert (Path(name).parent/link.split('#')[0]).is_file(),(name,link)
    README=read('README.md');ab=read('ABSTRACT.md');cff=read('CITATION.cff')
    assert README.startswith(ab+'\n![') and '## Abstract' in ab
    assert 200<=len(ab.split())-2<=250
    assert re.findall(r'\*\*([A-Za-z]+)\.\*\*',ab)==['Objective','Methods','Results','Limitations','Conclusions']
    assert ' '.join(ab.split('\n',1)[1].replace('**','').split())==' '.join(cff.split('abstract: |')[1].split())
    assert all(line in cff for line in ['cff-version: 1.2.0','name: ChatGPT 6.3 Astra','version: 1.0.0',"date-released: '2026-12-22'",'mi-rae-lab/gifford-2022-audit/releases/tag/v1.0.0'])
    assert '13.8 percentage points' in ab and '12.4 points' in ab and 'They do not establish equivalence' in ab
    assert len(re.findall('!\\[',README))==5
    fig=table('data/fig2.csv')
    assert len(fig)==10 and all(p['error_bar']=='±1 SD' for p in fig)
    assert [p['symbol'] for p in fig if p['symbol']]==['***','**','ns','**','****','*','ns','*']
    subprocess.run([sys.executable,'scripts/fig_read.py'],check=True,stdout=subprocess.DEVNULL)
    s=table('results/sidak.csv')
    assert len(s)==50 and {int(r['family']) for r in s}=={1,2,4,10,20}
    for r in s:
        assert abs(float(r['adjusted_if_raw'])-(1-(1-float(r['input']))**int(r['family'])))<2e-14
    for r in table('results/equivalence.csv'):
        assert (r['pass_TOST']=='True')==(D(r['low90'])>-D(r['margin']) and D(r['high90'])<D(r['margin']))==(D(r['TOST_p'])<D('.05'))
    for r in table('results/critical.csv'):
        assert 0<D(r['high'])-D(r['low'])<=D('1e-12')
    for r in table('results/tails.csv'):
        low=D(r['grid_low']);high=D(r['grid_high'])
        assert D(r['display_p_low'])<=low<D(r['density_quadrature'])<high<=D(r['display_p_high'])
        assert 0<high-low<=D('1e-20')
    eta=table('results/eta.csv')
    assert D(eta[0]['free_low'])>D(eta[0]['report_high']) and D(eta[1]['report_low'])<D(eta[1]['center'])<D(eta[1]['report_high'])
    proofs=json.loads(read('proof_status.json')); replay=json.loads(read('logs/lean-replay.json'))
    assert len(proofs['theorems'])==proofs['count']==68
    for r in proofs['theorems']:
        assert set(r['transitive_axioms'])<={'propext','Classical.choice','Quot.sound'}
        assert r['name'].split('.')[-1] in read(r['source']).splitlines()[r['line']-1]
        assert r['type'] and r['paper_scope'] and r['outside_proof']
    for p,d in proofs['source_sha256'].items():assert sha('lean/'+p)==d
    assert sha('scripts/replay.py')==proofs['replay_script_sha256']
    assert len(proofs['checker_exit'])==len(replay['checks'])==6
    assert all(r['exit']==proofs['checker_exit'][r['command'][0]]==0 for r in replay['checks'])
    for b in 'AB':
        e=replay['builds'][b]['export']
        assert e['sha256']==proofs['export_sha256']
        assert set(e['roots_checked_as_theorems'])=={t['name'] for t in proofs['theorems']}
    c=table('data/citations.csv'); bib=read('references.bib').lower()
    assert len(c)==len({r['id'] for r in c})==83
    for r in c:
        assert r['direction'] in {'backward','forward'}
        assert r['citing_doi'].lower() in bib and r['cited_doi'].lower() in bib,r['id']
        assert r['verdict'] in {'accurate','partial match','possible condition confusion','overgeneralization','unverified','explicit conflict'}
        if r['id']=='B001':assert r['contrast']=='fixed CIS 16 vs 8' and r['task']=='CNC' and r['verdict']=='accurate'
    assert 'Equivalence untested.' in README and 'single-step' in read('POSTHOC_AUDIT.md')
if __name__=='__main__':
    checks()
    if '--content-only' not in sys.argv:manifest()
    print('PASS: offline source ledger, contrasts, figures, intervals, proof metadata, citation and document checks'+('' if '--content-only' in sys.argv else ', file manifest'))
