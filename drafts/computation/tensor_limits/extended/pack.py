"""Package only the named sources, outputs and verification data. No weights."""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
import argparse
import os

def safe(name):
    p=PurePosixPath(name)
    return bool(p.parts) and not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name

def create(folder=None):
    base=Path(__file__).resolve().parent
    os.chdir(base)
    dest=Path('output/reproduce_neural_bounds.zip')
    dest.parent.mkdir(exist_ok=True)
    patterns=['README.md','requirements.txt','check_files.py','run_wolfram.ps1','build.py',
              'pack.py','review_pdf.py','paper/*.tex','code/*.wl','code/*.py',
              'data/*.txt','data/*.npz','data/*.json','output/pdf/neural_architecture_bounds.pdf']
    names=sorted({p.as_posix() for pat in patterns for p in Path('.').glob(pat) if p.name != 'routes.npz'})
    for p in patterns:
        if '*' not in p and p not in names:
            raise FileNotFoundError(p)
    assert len(list(Path('code').glob('*.wl')))==7 and len(list(Path('paper').glob('*.tex')))==29
    def put(z,name,content):
        assert safe(name) and len(content)<10_000_000
        info=ZipInfo(name,(2026,12,14,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        z.writestr(info,content,compress_type=ZIP_DEFLATED,compresslevel=8)
    with ZipFile(dest,'w') as z:
        lines=[]
        for name in names:
            p=Path(name)
            if p.is_symlink() or base not in p.resolve().parents:
                raise ValueError(name)
            b=p.read_bytes()
            put(z,name,b)
            lines.append(sha256(b).hexdigest()+'  '+name)
        put(z,'SHA256SUMS.txt',('\n'.join(lines)+'\n').encode('utf8'))
    with ZipFile(dest) as z:
        assert z.testzip() is None
        assert z.namelist()==names+['SHA256SUMS.txt'] and all(map(safe,z.namelist()))
        for line in z.read('SHA256SUMS.txt').decode().splitlines():
            h,name=line.split('  ',1)
            assert h==sha256(z.read(name)).hexdigest()
        if folder:
            d=(base/'tmp'/folder).resolve()
            if d.parent!=(base/'tmp').resolve() or d.exists():
                raise FileExistsError('Use a new directory name inside tmp/.')
            d.mkdir(parents=True)
            z.extractall(d)
            print('Extracted into',d)
    print('Archive size',dest.stat().st_size, 'hashed files',len(names), 'SHA-256',sha256(dest.read_bytes()).hexdigest())

if __name__=='__main__':
    opt=argparse.ArgumentParser()
    opt.add_argument('--replay-folder')
    create(opt.parse_args().replay_folder)
