"""Write only the project files that are explicitly listed or match project globs.
Use --verify for an isolated reconstruction from the minimal included inputs.
"""
from pathlib import Path
import os, hashlib, sys, subprocess, zipfile, tempfile, json
from rerun import wl_tasks
root=Path(__file__).resolve().parent
os.chdir(root)
main=['README.md','METHOD.md','ORDER.md','requirements.txt','requirements-paper.txt',
      'build.py','diagrams.py','rerun.py','review_pdf.py','verify_files.py','pack.py']
files=[Path(t) for t in main]+[Path(f'data/{z}_wolfram.txt') for z in wl_tasks]
for pat in ('code/*.py','code/*.wl','paper/*.tex','data/*.json',
            'output/pdf/tensor_geometry_field_guide.pdf'):
    files+=sorted(Path('.').glob(pat))
files=[p for p in files if p.as_posix() not in ('data/trace.json','data/whole.json')]
summaries={'data/independent.json','data/plans.json','data/robust.json','data/tomography.json'}
assert len(files)==len(set(files)) and all(f.is_file() and not f.is_symlink() for f in files)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
records={f.as_posix():digest(f) for f in files}
manifest=Path('SHA256SUMS.txt')
manifest.write_text(''.join(f'{h}  {k}\n' for k,h in sorted(records.items())),encoding='utf8',newline='\n')
archive=Path('output/tensor_geometry_experiments.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in files+[manifest]:z.write(f,arcname=f.as_posix())
with zipfile.ZipFile(archive,'r') as z:
    assert z.testzip() is None
    assert all(hashlib.sha256(z.read(k)).hexdigest()==v for k,v in records.items())
    print('Archive',archive,archive.stat().st_size,'bytes,',len(z.namelist()),'members, SHA-256',digest(archive),flush=True)
    if '--verify' in sys.argv:
        base=root/'tmp';base.mkdir(exist_ok=True)
        check=Path(tempfile.mkdtemp(prefix='replay_',dir=str(base)))
        print('Isolated root',check,flush=True)
        for member in z.namelist():
            assert check in (check/member).resolve().parents
            if member.startswith('code/') or member in summaries or member in ('rerun.py','data/seams.json'):
                z.extract(member,check)
        subprocess.run([sys.executable,'-B','rerun.py'],check=True,cwd=check)
        for relative in records:
            if relative.startswith('data/') and relative.endswith('.json') and relative not in summaries and relative!='data/provenance.json':
                assert json.loads((check/relative).read_text(encoding='utf8'))==json.loads(Path(relative).read_text(encoding='utf8')),relative
        print('Isolated replay matches regenerated JSON. Routing summaries used as inputs.',flush=True)
