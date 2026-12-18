"""Build a paginated Chinese PDF. Run from the directory containing this script.
Windows fonts, XeLaTeX, reportlab and PyMuPDF. The log keeps each page boundary.
"""
from pathlib import Path
import os, re, sys, math, json, subprocess, shutil
root=Path(__file__).resolve().parent
os.chdir(root)
work=Path('tmp/pdfs');work.mkdir(exist_ok=True,parents=True)
from diagrams import draw_all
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
        'bracketleftBig':'[','bracketrightBig':']','radicalbig':'√','producttext':'∏','productdisplay':'∏','integraldisplay':'∫','integraltext':'∫','summationtext':'∑','circlemultiplytext':'⊗','circleplustext':'⊕','circleplusdisplay':'⊕','bracketleftbigg':'[','bracketrightbigg':']','radicalBig':'√','radicalbigg':'√','radicalBigg':'√','tildewider':'˜','tildewidest':'˜','floorleftbig':'⌊','floorrightbig':'⌋','ceilingleftbig':'⌈','ceilingrightbig':'⌉','uniontext':'⋃','intersectiontext':'⋂','intersectiondisplay':'⋂','braceleftbig':'{','bracerightbig':'}','bracketleftBigg':'[','bracketrightBigg':']','angbracketleftbig':'⟨','angbracketrightbig':'⟩'}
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
        opts=spec.get(i,(1.30,5.2,7,11.50))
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
    areas=['Field guide','Tensor geometry','Shared indices','Network design','Motion library','Joint codes','Subrank','Scaling law','Photon interference','Observability','Detector design','Mixed states','Ternary cuts','Reconstruction','Organizations','Minimax design','Expert placement','Signal processing','Network optimum','Phase sensors','Erasure coding','Sound experiment','Open experiments','Reproduction','References'][:len(toc)]
    assert len(areas)==len(toc)
    for i,area in enumerate(areas):
        line(c,57,h-45,w-57,h-45);line(c,57,h-45,88,h-45,teal,2.7)
        label(c,57,h-34,'TENSOR GEOMETRY    /    FIELD NOTES',8.1,navy,'Helvetica-Bold')
        label(c,w-57,h-34,'RESEARCH ATLAS      14 DEC 2026',8.2,grey,a='right')
        line(c,57,43,w-57,43)
        label(c,57,27,area.upper(),8.2,grey,'Helvetica-Bold')
        label(c,w-57,26,f'{i+1:02}    /    {len(toc):02}',9.4,teal,'Helvetica-Bold',a='right')
        c.showPage()
    c.save();fm=fitz.open(framep)
    for i,pg in enumerate(raw):pg.show_pdf_page(pg.rect,fm,i,overlay=False)
    math_unicode(raw)
    raw.set_toc(toc)
    dest=Path('output/pdf/tensor_geometry_field_guide.pdf');dest.parent.mkdir(exist_ok=True,parents=True)
    raw.save(dest,garbage=4,deflate=True)
    fm.close();raw.close()
    reader=PdfReader(dest)
    assert len(reader.pages)==len(toc)==len(reader.outline)
    links=[a.get_object()['/A']['/URI'] for a in reader.pages[-1].get('/Annots',[]) if '/A' in a.get_object()]
    assert len(set(links))==22 and len(toc)==25
    if len(toc)==25:
        assert any('Arithmetic-tensor-geometry' in z for z in links)
        assert all(z.startswith('https://') and ' ' not in z for z in links)
    print('PDF checked',dest, 'size',dest.stat().st_size,'TOC',len(reader.outline),'distinct links',len(set(links)))
spec={i:(1.365,5.8,7.7,12.07) for i in (2,3,6,7,8,10,11,12,14,15,16,19,21,23)}
spec.update({7:(1.32,5.15,7.0,11.78),5:(1.32,5.3,7,11.67),9:(1.36,5.6,7.4,11.9), 13:(1.36,5.6,7.4,11.90),
   18:(1.35,5.6,7.4,11.8), 22:(1.32,5.35,7.4,11.8), 25:(1.395,3.2,4,11.0)})
if __name__=='__main__':
    draw_all(work)
    compose()
