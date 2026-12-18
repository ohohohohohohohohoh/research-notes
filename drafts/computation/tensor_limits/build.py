"""Rebuild on Windows with XeLaTeX, reportlab, PyMuPDF, and the named fonts."""
from pathlib import Path
import math, subprocess, sys, os
base=Path(__file__).resolve().parent
os.chdir(base)
temp=Path("tmp/pdfs")
temp.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(temp/"pkg"))
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as col
navy='#132E46'
teal='#00776D'
clay='#B24C28'
grey='#516B7E'
lt='#D2DFE4'

def label(c,x,y,st,size=9,color=grey,font='Helvetica',align='left'):
    c.setFillColor(col(color));c.setFont(font,size)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,y,st)

def line(c,x,y,xx,yy,color=lt,w=0.65):
    c.setStrokeColor(col(color));c.setLineWidth(w);c.line(x,y,xx,yy)

def circle(c,x,y,r,colour):
    c.setFillColor(col(colour));c.circle(x,y,r,fill=1,stroke=0)

def graph():
    c=canvas.Canvas(str(temp/'state.pdf'),pagesize=(476,157))
    X=lambda t:40+math.log(t/16,2)*39
    Y=lambda n:25+math.log(n/512,2)*11.5
    for n,tx in [(512,'512'),(2048,'2k'),(8192,'8k'),(32768,'32k'),(131072,'128k'),(524288,'512k')]:
        line(c,40,Y(n),360,Y(n));label(c,32,Y(n)-3,tx,8.5,grey,align='right')
    for t in [16,64,256,1024,4096]:
        x=X(t);label(c,x,6,f"{t:,}",8.8,grey,align='center')
    for f,color,txt,dy in [(lambda t:129*t,navy,'KV   528,384',-3),(lambda t:129*8,clay,'r = 8   1,032',0),(lambda t:644,teal,'5 features   644',-6)]:
        line(c,X(16),Y(f(16)),X(4096),Y(f(4096)),color,2.1)
        for t in [16,64,256,1024,4096]:circle(c,X(t),Y(f(t)),2.5,color)
        label(c,369,Y(f(4096))+dy,txt,10,color,'Helvetica-Bold')
    c.save()

def tree():
    c=canvas.Canvas(str(temp/'route.pdf'),pagesize=(476,117))
    for panel in range(2):
        x=panel*244
        color=[clay,teal][panel]
        label(c,x+2,101,['8 dispatches + 8 returns','2 dispatches + 2 returns'][panel],10,color,'Helvetica-Bold')
        for j in range(2):
            y=25+47*j
            c.setFillColor(col('#F0F5F6'));c.roundRect(x+128,y-18,100,36,4,fill=1,stroke=0)
            for i in range(4):
                yp=y+6*(i-1.5)
                if not panel: line(c,x+12,49,x+136,yp,color,1)
                line(c,x+136,y if panel else yp,x+168+i*17,yp,grey,0.72)
                circle(c,x+168+i*17,yp,3.4,navy)
            if panel:line(c,x+12,49,x+136,y,color,2)
            circle(c,x+136,y,3.6,color)
        circle(c,x+12,49,6,navy)
        label(c,x+2,31,'root',8)
        label(c,x+54,8,['128 KiB','32 KiB'][panel],11,color,'Helvetica-Bold')
    line(c,236,6,236,110)
    c.save()

def format_pages():
    raw=fitz.open(temp/'report.pdf')
    w,h=raw[0].rect.width,raw[0].rect.height
    titles=['Overview','Geometry','Exact state','Approximation','Lower bound','Retrieval','Expert routing','Evaluation','Evidence']
    if len(raw)!=len(titles):
        raise RuntimeError(f"Expected {len(titles)} pages, got {len(raw)}")
    fm=temp/'frame.pdf'
    c=canvas.Canvas(str(fm),pagesize=(w,h))
    for i,sec in enumerate(titles):
        line(c,57,h-46,w-57,h-46)
        line(c,57,h-46,90,h-46,teal,2.6)
        label(c,57,h-35,'COMPUTATION  /  TENSOR GEOMETRY',8.2,navy,'Helvetica-Bold')
        label(c,w-57,h-35,'RESEARCH NOTE     /     14 DEC 2026',8.2,grey,'Helvetica',align='right')
        line(c,57,43,w-57,43)
        label(c,57,27,sec.upper(),8.1,grey,'Helvetica-Bold')
        label(c,w-57,27,f"{i+1:02}    /    {len(titles):02}",9,teal,'Helvetica-Bold',align='right')
        c.showPage()
    c.save()
    frame=fitz.open(fm)
    for i,page in enumerate(raw):
        blocks=page.get_text('blocks')
        print(f'{i+1}: bottom {max(b[3] for b in blocks):.1f}, links {len(page.get_links())}')
        page.show_pdf_page(page.rect,frame,i,overlay=False)
    raw.set_toc([[1,st,i+1] for i,st in enumerate(['结论与比较尺度','算术张量几何','精确在线注意力','五个特征的循环构造','近似状态下界','容量、读取与电路','MoE 的最优通信','实际模型的评估','证据与复现'])])
    dest=Path('output/pdf/architecture_limits.pdf')
    dest.parent.mkdir(parents=True,exist_ok=True)
    raw.save(dest,garbage=4,deflate=True)
    raw.close();frame.close()

graph();tree()
pr=subprocess.run(['xelatex','--disable-installer','-interaction=nonstopmode','-halt-on-error','-output-directory=tmp/pdfs','report.tex'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
logs=pr.stdout.decode('utf-8','replace')
if pr.returncode:
    print(logs[-2200:])
    raise SystemExit(pr.returncode)
print('\n'.join(l for l in logs.splitlines() if 'full ' in l or 'Warning' in l or 'Missing character' in l))
format_pages()
