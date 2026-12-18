"""Build a paginated Chinese PDF. Run from the directory containing this script.
Windows fonts, XeLaTeX, reportlab and PyMuPDF. The log keeps each page boundary.
"""
from pathlib import Path
import os, re, sys, math, json, subprocess, shutil
root=Path(__file__).resolve().parent
os.chdir(root)
work=Path('tmp/pdfs');work.mkdir(exist_ok=True,parents=True)
sys.path[:0]=[str(root/'tmp/pkg'),str(root.parent/'tmp/pdfs/pkg')]
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import fitz,io
from fontTools.cffLib import CFFFontSet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
windir=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
pdfmetrics.registerFont(TTFont('ReportText',str(windir/'arial.ttf')))
pdfmetrics.registerFont(TTFont('ReportBold',str(windir/'arialbd.ttf')))
def canvas_for(filename,pagesize):
    return canvas.Canvas(filename,pagesize=pagesize,initialFontName='ReportText')
from pypdf import PdfReader
navy='#122F45';teal='#00756E';rust='#AD4826';grey='#486376';lt='#D1DEE2'
textp='#E5F3F1'
def label(c,x,y,t,fs=9,color=grey,font='Helvetica',a='left'):
    c.setFillColor(HexColor(color));c.setFont({'Helvetica':'ReportText','Helvetica-Bold':'ReportBold'}[font],fs)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[a](x,y,t)
def line(c,x,y,u,v,color=lt,lw=0.6):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x,y,u,v)
def dot(c,x,y,color,r=2.6):
    c.setFillColor(HexColor(color));c.circle(x,y,r,fill=1,stroke=0)
def path(c,z,color,lw=1.8):
    p=c.beginPath();p.moveTo(*z[0])
    for a in z[1:]:p.lineTo(*a)
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.drawPath(p)
def legend(c,x,y,text,color):
    line(c,x,y,x+18,y,color,1.9);dot(c,x+9,y,color,2.5)
    label(c,x+23,y-3,text,9.2,color,'Helvetica-Bold')
def phase():
    c=canvas_for(str(work/'phase.pdf'),pagesize=(480,158))
    X=lambda b:36+356*b
    Y=lambda y:25+104*(y-2)
    for v in (2,2.25,2.5,2.75,3):
        line(c,X(0),Y(v),X(1),Y(v))
        label(c,X(0)-6,Y(v)-3,f'{v:.2f}',9,grey,a='right')
    for b in (0,.25,.5,.75,1):
        line(c,X(b),Y(2),X(b),Y(3))
        label(c,X(b),8,f'{b:g}',9,grey,a='center')
    label(c,36,143,'Gate exponent',9.5,navy,'Helvetica-Bold')
    label(c,474,7,'Width exponent',8.6,grey,a='right')
    fn=lambda x:2 if x<=.5 else 2+(2*x-1)**2/(4*x)
    line(c,X(0),Y(2),X(1),Y(3),rust,2.2)
    path(c,[(X(j/200),Y(fn(j/200))) for j in range(201)],teal,2.3)
    for b in (0,.25,.5,.75,1):
        dot(c,X(b),Y(2+b),rust)
        dot(c,X(b),Y(fn(b)),teal)
    label(c,403,Y(3)-3,'Direct   3',10,rust,'Helvetica-Bold')
    label(c,403,Y(2.25)-3,'Best   2.25',10,teal,'Helvetica-Bold')
    label(c,X(.5)-2,36,'b = 1/2',8.5,teal,'Helvetica-Bold',a='right')
    c.save()
def loads():
    c=canvas_for(str(work/'loads.pdf'),pagesize=(480,130))
    d=json.loads(Path('data/confirmed_placement.json').read_text())['performance']
    left=sorted(d['cn_test_optimal']['cn_test']['loads'],reverse=True)
    right=sorted(json.loads(Path('data/branch_proof.json').read_text())['stats']['loads'],reverse=True)
    X=lambda j:55+j*54
    Y=lambda v:21+12*v
    legend(c,36,116,'Minimum visits',rust);legend(c,163,116,'Minimum visits with cap',teal)
    label(c,474,113,'Load / mean',9.3,navy,'Helvetica-Bold',a='right')
    for v in (0,2,4,6):
        line(c,28,Y(v),455,Y(v))
        label(c,22,Y(v)-3,str(v),9,grey,a='right')
    for i,(l,r) in enumerate(zip(left,right)):
        for ct,off,color in [(l,-9,rust),(r,9,teal)]:
            c.setFillColor(HexColor(color))
            c.rect(X(i)+off-7.5,Y(0),15,Y(ct/4096)-Y(0),stroke=0,fill=1)
        label(c,X(i),6,str(i+1),8.5,grey,a='center')
    c.setDash(3,2);line(c,28,Y(1.25),455,Y(1.25),navy,.95);c.setDash()
    label(c,455,Y(1.25)+4,'cap 1.25',8.8,navy,'Helvetica-Bold',a='right')
    label(c,46,Y(left[0]/4096)+3,'6.40',9,rust,'Helvetica-Bold',a='center')
    c.save()
def timing():
    c=canvas_for(str(work/'timing.pdf'),pagesize=(480,194))
    series=json.loads(Path('data/static_graph.json').read_text())['times']
    X=lambda n:35+352*math.log2(n/16)/math.log2(511/16)
    Y=lambda v:23+17.8*v
    legend(c,31,182,'Full KV',navy);legend(c,135,182,'Layer inputs',teal);legend(c,263,182,'Token IDs',rust)
    label(c,475,179,'Time (ms)',9.3,navy,'Helvetica-Bold',a='right')
    for v in (0,2,4,6,8):
        line(c,30,Y(v),405,Y(v));label(c,21,Y(v)-3,str(v),9,grey,a='right')
    for n in (16,64,128,256,511):
        label(c,X(n),6,str(n),9,grey,a='center')
    for k,color,off in [('ids',rust,4.5),('latent',teal,0),('kv',navy,-4.5)]:
        pts=[]
        for d in series:
            a=d['schemes'][k];x=X(d['t'])+off
            pts.append((x,Y(a['median_ms'])))
            line(c,x,Y(a['p10_ms']),x,Y(a['p90_ms']),color,.75)
            for key in ('p10_ms','p90_ms'):line(c,x-2,Y(a[key]),x+2,Y(a[key]),color,.7)
        path(c,pts,color,1.85)
        for x,y in pts:dot(c,x,y,color,2.5)
        last=series[-1]['schemes'][k]['median_ms']
        label(c,412,Y(last)-3,f'{last:.3f} ms',9.3,color,'Helvetica-Bold')
    label(c,474,5,'History length',8.8,grey,a='right')
    c.save()
def math_unicode(doc):
    # XeTeX embeds TeX's extension font with built-in encoding but occasionally
    # omits ToUnicode. Map only actually embedded glyphs, leaving drawings intact.
    mapping={'parenleftBig':'(', 'parenrightBig':')','parenleftBigg':'(', 'parenrightBigg':')',
        'parenleftex':'⎜','parenrightex':'⎟','uniondisplay':'⋃',
        'parenleftbig':'(', 'parenrightbig':')','bracketleftbig':'[','bracketrightbig':']',
        'vextenddouble':'∥','parenlefttp':'⎛','parenrighttp':'⎞','bracketlefttp':'⎡','bracketrighttp':'⎤',
        'bracketleftbt':'⎣','bracketrightbt':'⎦','bracelefttp':'⎧','braceleftbt':'⎩','braceleftmid':'⎨',
        'braceex':'⎪','parenleftbt':'⎝','parenrightbt':'⎠','circlemultiplydisplay':'⨂',
        'summationtext':'∑','uniontext':'⋃','summationdisplay':'∑','hatwide':'ˆ','tildewide':'˜',
        'bracketleftBig':'[','bracketrightBig':']','radicalbig':'√'}
    for ref in {s[0] for page in doc for s in page.get_fonts(full=True) if s[3].endswith('CMEX10')}:
        if doc.xref_get_key(ref,'ToUnicode')[0]!='null':continue
        cff=CFFFontSet();cff.decompile(io.BytesIO(doc.extract_font(ref)[3]),None)
        pairs=[f'<{i:02X}> <{ord(mapping[g]):04X}>' for i,g in enumerate(cff[cff.fontNames[0]].Encoding) if g!='.notdef']
        rows=['/CIDInit /ProcSet findresource begin','12 dict begin','begincmap',
          '/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def',
          '/CMapName /ExtensionUnicode def','/CMapType 2 def','1 begincodespacerange',
          '<00> <FF>','endcodespacerange',str(len(pairs))+' beginbfchar',*pairs,'endbfchar',
          'endcmap','CMapName currentdict /CMap defineresource pop','end','end']
        refmap=doc.get_new_xref();doc.update_object(refmap,'<<>>')
        doc.update_stream(refmap,'\n'.join(rows).encode('ascii'))
        doc.xref_set_key(ref,'ToUnicode',str(refmap)+' 0 R')
def compose():
    parts=[Path('paper/header.tex').read_text(encoding='utf-8')]
    toc=[]
    for i,src in enumerate(sorted(Path('paper').glob('[0-9][0-9].tex')),start=1):
        assert int(src.stem)==i
        s=src.read_text(encoding='utf-8')
        title=re.search(r'\\head\{[^\n]*?\}\{(.*?)\}',s)[1]
        toc.append([1,title,i])
        opts=spec.get(i,(1.315,5.4,7.8,11.70))
        adjust=r'\begingroup\linespread{%.3f}\fontsize{%.2f}{%.2f}\selectfont\setlength{\parskip}{%.2fpt}\setlength{\abovedisplayskip}{%.2fpt}\setlength{\belowdisplayskip}{%.2fpt}'%(opts[0],opts[3],1.215*opts[3],opts[1],opts[2],opts[2])
        parts+=[r'\typeout{SECTION '+str(i)+r' START \thepage}',adjust,s,r'\par\endgroup',r'\newpage']
    parts.append(r'\end{document}')
    (work/'source.tex').write_text('\n'.join(parts)+'\n',encoding='utf8')
    pr=subprocess.run(['xelatex','--disable-installer','-interaction=nonstopmode','-halt-on-error','-output-directory='+work.as_posix(),str(work/'source.tex')],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    logs=pr.stdout.decode('utf-8','replace')
    if pr.returncode:
        print(logs[-1943:]);raise SystemExit(pr.returncode)
    issues=[l for l in logs.splitlines() if 'Overfull' in l or 'Missing character' in l or 'Font Warning' in l or 'Warning:' in l]
    print('\n'.join(issues[:28]))
    boundaries=[int(x) for x in re.findall(r'SECTION \d+ START (\d+)',logs)]
    raw=fitz.open(work/'source.pdf')
    print('pages',len(raw),'sections',len(toc))
    for i,pg in enumerate(raw):
        a=pg.get_text('blocks')
        lo=min([q[0] for q in a],default=0);ri=max([q[2] for q in a],default=0);bot=max([q[3] for q in a],default=0)
        print(f'{i+1:2}  x={lo:.1f}..{ri:.1f}   bottom={bot:.1f}  {len(pg.get_links()):2} links    '+pg.get_text().splitlines()[0][:24])
    if len(raw)!=len(toc) or boundaries!=list(range(1,len(toc)+1)):raise RuntimeError('Check page breaks: '+str(boundaries))
    w,h=raw[0].rect.width,raw[0].rect.height
    framep=work/'frame.pdf'
    c=canvas_for(str(framep),pagesize=(w,h))
    areas=['Findings','Tensor geometry']+['Batch attention']*4+['Online attention']*3+['Uniform approximation']*4+['Recurrent networks']*3+['Mixture of experts']*4+['Measurements']*2+['One common task']*4+['Verification','Sources']
    assert len(areas)==len(toc)
    for i,area in enumerate(areas):
        line(c,57,h-45,w-57,h-45);line(c,57,h-45,88,h-45,teal,2.7)
        label(c,57,h-34,'TENSOR GEOMETRY    /    COMPUTATION',8.1,navy,'Helvetica-Bold')
        label(c,w-57,h-34,'RESEARCH REPORT      14 DEC 2026',8.2,grey,a='right')
        line(c,57,43,w-57,43)
        label(c,57,27,area.upper(),8.2,grey,'Helvetica-Bold')
        label(c,w-57,26,f'{i+1:02}    /    {len(toc):02}',9.4,teal,'Helvetica-Bold',a='right')
        c.showPage()
    c.save();fm=fitz.open(framep)
    for i,pg in enumerate(raw):pg.show_pdf_page(pg.rect,fm,i,overlay=False)
    math_unicode(raw)
    raw.set_toc(toc)
    dest=Path('output/pdf/neural_architecture_bounds.pdf');dest.parent.mkdir(exist_ok=True,parents=True)
    raw.save(dest,garbage=4,deflate=True)
    fm.close();raw.close()
    reader=PdfReader(dest)
    assert len(reader.pages)==28 and len(reader.outline)==28
    links=[a.get_object()['/A']['/URI'] for a in reader.pages[-1].get('/Annots',[]) if '/A' in a.get_object()]
    assert len(set(links))==22 and all(z.startswith('https://') and ' ' not in z for z in links)
    assert any('Arithmetic-tensor-geometry' in z for z in links)
    print('PDF checked',dest, 'size',dest.stat().st_size,'TOC',len(reader.outline),'distinct links',len(set(links)))
spec={
  1:(1.255,4.45,5.5,11.05), 5:(1.28,5.1,7,11.55), 7:(1.39,6.1,8,11.90),
  8:(1.245,4.3,6,11.15),11:(1.265,4.2,5.3,11.05),
  15:(1.39,6.3,8.4,11.9),16:(1.26,4.6,7.2,11.35),17:(1.285,5.1,6.3,11.35),
  19:(1.27,4.7,6.2,11.25),21:(1.31,5.4,6.9,11.55),22:(1.245,4.4,6.0,11.02),
  23:(1.28,4.7,6.4,11.4),24:(1.34,5.3,6.7,11.70),25:(1.31,4.6,6.0,11.47),
  26:(1.315,5.1,6.6,11.60),27:(1.26,4.6,6.4,11.25),28:(1.40,5.2,6.5,11.3)
}
if __name__=='__main__':phase();loads();timing();compose()
