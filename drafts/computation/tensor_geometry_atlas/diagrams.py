"""Vector diagrams from the numerical and symbolic certificates."""
from pathlib import Path
import json,math,os,itertools
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import sqrt,cos,sin,pi
W=480
ink='#172F44';jade='#00675D';coral='#AC421F';stone='#4A6376';hair='#C9DADC';light='#E8F3F1';lightr='#FAECE6';gold='#AC7818'
F=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
for n,p in [('regular','msyh.ttc'),('bold','msyhbd.ttc')]:
    pdfmetrics.registerFont(TTFont(n,str(F/p),subfontIndex=0))
def begin(name,h):
    global cn
    cn=canvas.Canvas(str(tmp/(name+'.pdf')),pagesize=(W,h),initialFontName='regular')
    cn.setLineCap(1);cn.setLineJoin(1)
def label(x,y,t,size=9.5,color=stone,where=1,b=False):
    cn.setFillColor(HexColor(color));cn.setFont('bold' if b else 'regular',size)
    [cn.drawString,cn.drawCentredString,cn.drawRightString][where](x,y,str(t))
def line(x,y,a,b,c=hair,w=.6):
    cn.setLineWidth(w);cn.setStrokeColor(HexColor(c));cn.line(x,y,a,b)
def rail(x,y,w,h,c):
    cn.setFillColor(HexColor(c));cn.rect(x,y,w,h,stroke=0,fill=1)
def dot(x,y,c,r=3.5):
    cn.setFillColor(HexColor(c));cn.circle(x,y,r,fill=1,stroke=0)
def node(x,y,c,r=4):
    dot(x,y,'#FFFFFF',r+1);dot(x,y,c,r)
def data(name):return json.loads(Path('data',name+'.json').read_text(encoding='utf8'))
def trig(cx,cy,r,n=3):
    return [(cx+r*sin(2*pi*i/n),cy+r*cos(2*pi*i/n)) for i in range(n)]
def join(p,x,y,c=jade,w=1.6):
    line(*p[x],*p[y],c,w)
def end():cn.showPage();cn.save()
def cover():
    begin('cover',139)
    for x in (158,322):line(x,8,x,131)
    q=trig(78,74,43,6)
    for i in range(6):
        join(q,i,(i+1)%6,stone,1.55)
        line(*q[i],78,74,jade,1.6)
    for pos in q:node(*pos,ink,4)
    node(78,74,coral,6)
    for j in (0,1,2):
        for k in range(4):
            x=195+45*j;y=42+23*k
            if j<2:
                line(x,y,x+45,42+23*((k*3+j+1)%4),hair,1.5)
                line(x,y,x+45,y,coral if k==2 else jade,1.5)
    for j in range(3):
        for k in range(4):node(195+45*j,42+23*k,coral if k==2 else jade,4.1)
    for idx,deg in enumerate([0,120,240]):
        x=403+36*sin(deg*pi/180);y=73+36*cos(deg*pi/180)
        a=trig(x,y,13,12)
        for k in range(12):join(a,k,(k+1)%12,hair,1)
        th=[0,pi/4,-pi/4][idx]
        line(x,y,x+11*cos(th),y+11*sin(th),jade if idx!=2 else coral,2)
        dot(x,y,jade if idx!=2 else coral,2.2)
    q=trig(403,73,36)
    for i in range(3):
        a,b=q[i],q[(i+1)%3]
        line(.77*a[0]+.23*b[0],.77*a[1]+.23*b[1],.23*a[0]+.77*b[0],.23*a[1]+.77*b[1],ink,1.3)
    for x,s in [(78,'把索引放在哪里'),(240,'怎样让片段不串配'),(403,'哪些读数能看到相位')]:
        label(x,7,s,10.5,ink,1,True)
    end()
def fabric():
    begin('fabric',161)
    for col,x in enumerate([80,240,400]):
        p=trig(x,74,53)+trig(x,74,53/8)
        if col==0:
            for i in range(3):
                join(p,i,(i+1)%3,jade,1.25);join(p,i+3,(i+1)%3+3,jade,1.25)
                join(p,i,i+3,coral,2.5)
        if col==1:
            distance=lambda x,y:math.dist(p[x],p[y])
            cycles=[(0,)+t for t in itertools.permutations(range(1,6))]
            u=min(cycles,key=lambda z:sum(distance(i,j) for i,j in zip(z,z[1:]+z[:1])))
            for i,j in zip(u,u[1:]+u[:1]):join(p,i,j,jade,1.9)
        if col==2:
            for i in range(3):join(p,i,i+3,ink,1.8)
            for i in range(3,5):join(p,i,i+1,ink,1.8)
        for i,u in enumerate(p):node(*u,ink if i<3 else coral,3 if i<3 else 2.35)
        label(x,144,['最优张量网络','最短单环','实际广播树'][col],10.6,ink,1,True)
        label(x,17,['22.1913','22.5662','24.4641'][col],11.7,jade if col==0 else ink,1,True)
    end()
def matrices():
    begin('masks',144)
    lists=data('seams')['seams']['4'];D=data('labels')['4']['one_copy']
    for i,x in enumerate((9,166)):
        y=4;s=3.62
        for j in range(0,33,4):
            line(x+j*s,y,x+j*s,y+32*s,hair,.4)
            line(x,y+j*s,x+32*s,y+j*s,hair,.4)
        cells={(t[i],t[i+1]) for t in D}
        for row,js in enumerate(lists[i]):
            for col in js:
                rail(x+col*s+.2,y+(31-row)*s+.2,s-.4,s-.4,'#83AFA9')
        for row,col in cells:
            dot(x+(col+.5)*s,y+(31-row+.5)*s,coral,2.4)
        label(x+16*s,129,['首段连到中段','中段连到尾段'][i],10,ink,1,True)
    for j,t in enumerate(['首段','中段','尾段']):label(330+j*53,129,t,10,jade,1,True)
    for i,t in enumerate(D):
        for j,v in enumerate(t):label(330+j*53,108-i*14.3,str(v),9.3,ink)
    end()
def growth():
    begin('growth',134)
    pairs=data('seams_proof')['4']['blocks']
    X=lambda n:35+379*(n-1)/31
    Y=lambda y:20+(y-18)*46
    r={(1,1):1};z=[]
    for n in range(1,33):
        q={}
        for (a,b),m in r.items():
            for l,w in pairs:
                u=(a*l,b*w);q[u]=q.get(u,0)+m
        r=q
        y=sum(min(a,b)*m for (a,b),m in r.items())**(1/n)
        z.append((X(n),Y(y)))
    final=y
    assert abs(final-19.58031484920101)<1.e-11
    for y in [18,18.5,19,19.5,20]:
        line(35,Y(y),414,Y(y));label(27,Y(y)-3,f'{y:g}',8.8,stone,2)
    for a,b in zip(z,z[1:]):line(*a,*b,jade,2)
    for j in (1,4,8,16,24,32):
        node(*z[j-1],jade,2.5);label(X(j),4,j,8.8)
    v=data('seams_proof')['4']['limit_numerical'][1]
    cn.setDash(3,2.5);line(35,Y(v),414,Y(v),coral,1);cn.setDash()
    label(420,Y(v)-4,'19.9480',9.5,coral,0,True)
    label(420,z[-1][1]-4,f'{final:.4f}',9.5,jade,0,True)
    label(469,4,'联合组数',8.7,stone,2)
    label(35,122,'每组等效通道数',9.25,ink,0,True)
    end()
def photons():
    begin('photons',127)
    q=data('optics')['optimal'][0]['mass']
    for i in range(3):
        x=89+149*i
        label(x,112,'余数 '+str(i),10.6,ink,1,True)
        for j,c in enumerate([jade,coral]):
            y=69-j*27
            width=q[j][i]*170
            rail(x-66,y,85,12,'#EFF3F4')
            rail(x-66,y,width,12,c)
            label(x-78,y+2,('甲','乙')[j],9.5,c,1,True)
            label(x+23,y+2,f'{q[j][i]:.2%}',9.3,c,0,True)
        label(x-6,12,['随机猜','判乙','判甲'][i],10.4,stone if i==0 else (coral if i==1 else jade),1,True)
    end()
def front():
    begin('front',136)
    rows=data('robust')['relocation']
    X=lambda n:39+n*51
    Y=lambda y:19+1.09*y
    for y in (0,20,40,60,80):
        line(X(0),Y(y),X(8),Y(y));label(31,Y(y)-3,str(y)+'%',8.3,stone,2)
    z=[(X(d['moves']),Y(100*(d['value']-1))) for d in rows]
    for a,b in zip(z,z[1:]):
        line(*a,b[0],a[1],jade,1.8);line(b[0],a[1],*b,jade,1.8)
    for i,pt in enumerate(z):
        node(*pt,coral if i in [0,5,7] else jade,2.9)
        if i in [0,5,7]:
            label(pt[0]+(23 if not i else -2),pt[1]+(12 if i==5 else 7),f'{rows[i]["value"]-1:.2%}',8.8,coral,1,True)
    for m in range(9):label(X(m),3,m,8.7)
    label(467,122,'迁移预算与最坏相对开销',9.6,ink,2,True)
    end()
def fft():
    begin('fft',155)
    ids=data('fourier16')['order']
    for l,order in enumerate((list(range(16)),ids)):
        cx=lambda i:19+i*29.5
        level=78*(1-l)
        label(6,level+63,['连续编号分组','从最低位开始分组'][l],10.2,ink,0,True)
        label(474,level+63,['中心每向 8','中心每向 4'][l],10.2,coral if not l else jade,2,True)
        for i,num in enumerate(order):
            x=cx(i)
            label(x,level+3,str(num),9,jade if num%2==0 else coral,1,True)
            dot(x,level+19,jade if num%2==0 else coral,2.25)
        for j in (1,2,4):
            for a in range(0,16,2*j):
                x,u=cx((2*a+j-1)/2),cx((2*a+3*j-1)/2)
                y=level+19+10*(j.bit_length()-1)
                for t in [x,u]:line(t,y+2,(x+u)/2,y+10,stone,1.06)
        line(cx(3.5),level+49,cx(11.5),level+49,[coral,jade][l],2.3 if not l else 1.4)
    end()
def digits():
    begin('digits',106)
    line(36,48,448,48,stone,1)
    for j,(x,tag,out) in enumerate([(36,'中心',''),(94,'模 6','模 6'),(211,'模 12','二进制第 2 位'),(328,'模 18','三进制第 2 位'),(445,'模 20','模 5')]):
        node(x,48,jade if j else ink,4)
        label(x,65,tag,10.6,ink,1,True)
        if j:
            label(x,24,out,9.5,jade,1,True);label(x,6,'距离 '+str(2*j-1),8.8,stone)
            line(x,87,36,87,jade,.8)
            line(36,87,40,90,jade,.8);line(36,87,40,84,jade,.8)
    end()
def voices():
    begin('voices',139)
    notes=data('music')['phrases']
    for w,q in enumerate(['A','B']):
        x=19+238*w
        label(x+96,123,'旋律'+('甲','乙')[w],10.7,ink,1,True)
        for j,s in enumerate(['D4','F#4','A4','B4','D5']):
            y=24+(j*20)
            label(x,y-3,s,7.8,stone,2)
            line(x+5,y,x+207,y,hair,.65)
        for j,m in enumerate(notes[q]['recovered']):
            y=24+20*m
            t=x+18+25*j
            rail(t-9,y-2.5,19,5,(jade,coral)[w])
            label(t,5,m,8.8,stone)
    end()
def draw_all(work):
    global tmp
    tmp=work
    for f in (cover,fabric,matrices,growth,photons,front,fft,digits,voices):f()
