from pathlib import Path
from PIL import Image
from subprocess import run
import fitz,json,sys
prefix=Path('tmp/pdfs')
prefix.mkdir(parents=True,exist_ok=True)
file=Path('output/pdf/tensor_geometry_field_guide.pdf')
pr=run(['pdftoppm','-r','119','-png',str(file),str(prefix/'proof')],capture_output=True)
print('Poppler',pr.returncode,'stderr (unique)',sorted(set(pr.stderr.decode(errors='replace').splitlines())))
assert pr.returncode==0
doc=fitz.open(file)
assert len(doc)==25 and len(doc.get_toc())==25
assert len({ref['uri'] for ref in doc[-1].get_links() if 'uri' in ref})>=20
for j in range(7):
    paper=Image.new('RGB',(2*454+12,2*646+12),'#D4DDE2')
    for i in range(4):
        k=j*4+i+1
        if k>len(doc):break
        img=Image.open(prefix/f'proof-{k:02}.png').convert('RGB')
        img.thumbnail((454,646),Image.Resampling.LANCZOS)
        paper.paste(img,((i%2)*(454+12),(i//2)*(646+12)))
        p=doc[k-1]
        tx=p.get_text()
        assert len(tx)>122 and not any(b in tx for b in ['\ufffd','\x00','????'])
        assert all(b[0]>39 and b[2]<556 and b[1]>20 and b[3]<826 for b in p.get_text('blocks'))
    paper.save(prefix/f'proofs{j}.png')
print('page order',[p[1] for p in doc.get_toc()])
print('Page geometry, text integrity, links passed.')
