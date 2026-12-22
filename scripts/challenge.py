"""Exercise a clean control, isolated single mutations and final recovery in a disposable copy."""
from pathlib import Path
import tempfile,shutil,subprocess,sys,json
base=Path(__file__).resolve().parents[1]
cases=[
('printed value','data/means.csv','56.8','56.9','recalculation'),
('strict inequality','results/contrasts.csv','<0.011','>0.011','recalculation'),
('decimal bound','data/ledger.csv','56.75','56.76','recalculation'),
('task','results/contrasts.csv','CNC,C8,C12','BabyBio,C8,C12','recalculation'),
('condition','results/contrasts.csv','CNC,C8,C12','CNC,C8,C16','recalculation'),
('SD versus SEM','data/fig2.csv','±1 SD','±1 SEM','unit'),
('Sidak method','results/sidak.csv','10,.004,0.0392876264971898','10,.004,0.04','identity'),
('equivalence claim','README.md','Equivalence untested.','Equivalence established.','claim lock'),
('theorem proposition','lean/Scores.lean','81.35','80.35','proof source digest'),
('citation','data/citations.csv','fixed CIS 16 vs 8','fixed CIS 16 vs 4','claim lock'),
('CSV shape','data/citations.csv','B001,backward','B001,extra,backward','row shape'),
('figure','figures/means.png',None,None,'PNG format'),
('abstract','ABSTRACT.md','13.8','13.9','cross-file text'),
('permutation of images','figures/means.png',None,None,'manifest only'),
('checksum','SHA256SUMS',None,None,'manifest only')]
def run(root,full=False):
    cmd=[sys.executable,'verify.py']+([] if full else ['--content-only'])
    return subprocess.run(cmd,cwd=root,capture_output=True).returncode
with tempfile.TemporaryDirectory() as t:
    root=Path(t)/'copy'
    shutil.copytree(base,root,ignore=shutil.ignore_patterns('.git','__pycache__'))
    assert run(root,True)==0
    log=[]
    for label,name,old,new,kind in cases:
        target=root/name
        before=target.read_bytes()
        if old is not None:
            assert old.encode() in before,label
            after=before.replace(old.encode(),new.encode(),1)
        elif label=='figure':after=before[:70]+bytes([before[70]^1])+before[71:]
        elif label=='checksum':after=b'X'+before[1:]
        else:after=(root/'figures/individual.png').read_bytes()
        assert after!=before
        target.write_bytes(after)
        c=run(root)
        assert (c==0)==(kind=='manifest only'),label
        m=run(root,True) if c==0 else None
        assert m!=0
        log.append(dict(case=label,file=name,detection=kind,content_exit=c,additional_manifest_run_exit=m))
        target.write_bytes(before)
    assert run(root,True)==0
    print(json.dumps(dict(clean_exit=0,mutations=log,recovery_exit=0),indent=2))
