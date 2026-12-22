/* Integer Bernstein verifier. Build as a shared library with -O3 -ftrapv
   and no fast-math. 64-bit and 128-bit signed overflow must trap.
   No floating arithmetic is used, even for support phase selection. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API __attribute__((visibility("default")))
#endif
typedef int64_t L;
typedef __int128 H;
typedef struct { L a,b; } It;
typedef struct { H a,b; } Wide;
#define CHECK(c) do{if(!(c)){fprintf(stderr,"failed invariant %s at %d\n",#c,__LINE__);abort();}}while(0)
#define UNIT ((L)2048)
#define PH ((L)1<<44)
#define SH 38
#define SMALL 19
#define WT 66
static L fit(H v){ CHECK(v>=INT64_MIN && v<=INT64_MAX); return (L)v; }
static L mx(L a,L b){return a>b?a:b;}
static L mn(L a,L b){return a<b?a:b;}
static L plus(L x){return mx(x,0);}
static H floorQ(H n,H d){return n/d-(n%d<0);}
static H ceilQ(H n,H d){return -floorQ(-n,d);}
static void put(uint64_t *p,H x){
    p[0]=(uint64_t)x; p[1]=(uint64_t)((unsigned __int128)x>>64);
}
static Wide prod(It x,It y){
    H a=(H)x.a*y.a,b=(H)x.a*y.b,c=(H)x.b*y.a,d=(H)x.b*y.b;
    H l=a<b?a:b, h=a>b?a:b;
    if(c<l)l=c;
    if(d<l)l=d;
    if(c>h)h=c;
    if(d>h)h=d;
    return (Wide){l,h};
}
static Wide minus(Wide x,Wide y){ return (Wide){x.a-y.b,x.b-y.a}; }
static Wide times2(Wide x){return (Wide){2*x.a,2*x.b};}
static Wide neg(Wide x){return (Wide){-x.b,-x.a};}
static It reduce(Wide w,int bits){
    H den=(H)1<<(120-bits);
    return (It){fit(floorQ(w.a,den)),fit(ceilQ(w.b,den))};
}
typedef struct { L p[9]; It wt; } Coef;
typedef struct { L lo[9],hi[9],peak[5]; Coef v[25]; } Cell;
typedef struct { L a[6]; } Moment;
typedef struct { int count,polar; Moment *m; Cell *c; H errors[3]; } Grid;
static int binom[5][5]={{1},{1,1},{1,2,1},{1,3,3,1},{1,4,6,4,1}};
static L power(L x,int e){ L v=1; while(e-->0)v*=x; return v; }
/* Actual controls multiplied by D=12*d^4, x=(i+t)/d. */
static L ctl(int d,int i,int k,int p){
    L v=0;
    for(int j=0;j<=k && j<=p;j++)
        v+=binom[p][j]*binom[k][j]*(12/binom[4][j])*power(i,p-j);
    return v*power(d,4-p);
}
static void rotate(L *a,L *b,int k){
    while(k-->0){ L s=*a; *a=-*b; *b=s; }
}
static void fill(Grid *g,int idx,int d,int i,int j,It *u,It *v){
    Cell *c=g->c+idx;
    Wide w[6]={0};
    if(g->polar){
        w[0]=prod(u[0],v[1]); w[1]=neg(prod(u[0],v[2]));
        w[2]=prod(u[1],v[0]);
        w[4]=prod(u[2],v[1]); w[5]=prod(u[2],v[2]);
    }else{
        w[0]=prod(u[0],v[0]); w[2]=prod(u[1],v[0]); w[3]=prod(u[0],v[1]);
        w[4]=minus(prod(u[2],v[0]),prod(u[0],v[2]));
        w[5]=times2(prod(u[1],v[1]));
    }
    for(int k=0;k<6;k++){
        It x=reduce(w[k],60);
        CHECK(x.a<=x.b && x.b-x.a<=16);
        g->m[idx].a[k]=x.a;
        g->errors[k/2]+=(H)(x.b-x.a)*PH;
    }
    for(int k=0;k<9;k++){c->lo[k]=INT64_MAX; c->hi[k]=INT64_MIN;}
    L D=12*power(d,4);
    H den=(H)D*D;
    for(int l=0;l<5;l++){
        if(g->polar)c->peak[l]=reduce(prod(u[8],v[3+l]),WT).b;
        for(int k=0;k<5;k++){
            Coef *f=c->v+5*k+l;
            f->wt=reduce(prod(u[3+k],v[3+l]),WT);
            CHECK(f->wt.a>=0 && f->wt.b>=f->wt.a);
            H x=ctl(d,i,k,1),x2=ctl(d,i,k,2),x3=ctl(d,i,k,3),x4=ctl(d,i,k,4);
            int jj=g->polar? j%d : j;
            L y=ctl(d,jj,l,1),y2=ctl(d,jj,l,2),y3=ctl(d,jj,l,3),y4=ctl(d,jj,l,4);
            H s[9];
            if(!g->polar){
                H r2=(x2+y2)*D;
                s[0]=den; s[1]=r2-den; s[2]=(x4+y4)*D+2*x2*y2-4*r2+2*den;
                s[3]=x*D; s[4]=(H)y*D; s[5]=(x2-y2)*D; s[6]=2*x*y;
                s[7]=(x3-2*x)*D+x*y2; s[8]=(H)(y3-2*y)*D+y*x2;
            }else{
                L p=D+2*y2+y4,a=D-y4,b=2*(y+y3),e=D-6*y2+y4,f2=4*(y-y3);
                rotate(&a,&b,j/d); rotate(&e,&f2,2*(j/d));
                s[0]=(H)D*p; s[1]=(x2-D)*p; s[2]=(x4-4*x2+2*D)*p;
                s[3]=x*a; s[4]=x*b; s[5]=x2*e; s[6]=x2*f2;
                s[7]=(x3-2*x)*a; s[8]=(x3-2*x)*b;
            }
            for(int m=0;m<9;m++){
                L z=fit(floorQ(s[m]*((H)1<<SH),den));
                f->p[m]=z;
                L a=fit(floorQ(z,(L)1<<(SH-SMALL)));
                c->lo[m]=mn(c->lo[m],a);
                c->hi[m]=mx(c->hi[m],a+1);
            }
        }
    }
}
API Grid *newgrid(int mode,It *lhs,It *rhs){
    int d=abs(mode), pol=mode<0;
    CHECK(d==2||d==4||d==8||d==16||d==32);
    Grid *g=calloc(1,sizeof(*g)); CHECK(g);
    int ni=(pol?8:16)*d,nj=(pol?4:16)*d;
    g->count=ni*nj; g->polar=pol;
    g->m=calloc(g->count,sizeof(Moment));g->c=calloc(g->count,sizeof(Cell));
    CHECK(g->m && g->c);
    for(int i=0;i<ni;i++) for(int j=0;j<nj;j++)
        fill(g,i*nj+j,d,pol?i:i-8*d,pol?j:j-8*d,lhs+9*i,rhs+9*j);
    return g;
}
API void release(Grid *g){free(g->m); free(g->c); free(g);}
/* Normalize to 50 significant bits, then round each phase component toward
   zero after dividing by an integer upper bound for the Euclidean norm. */
static H scaled(H a,int e){
    if(e>=0)return a*((H)1<<e);
    H b=(a<0?-a:a)>>(-e);
    return a<0?-b:b;
}
static void phase(H x,H y,L *u,L *v){
    H a=x<0?-x:x,b=y<0?-y:y;
    if(!a && !b){*u=0; *v=0; return;}
    H t=a>b?a:b;
    uint64_t hi=(uint64_t)(t>>64);
    int bits=hi?128-__builtin_clzll(hi):64-__builtin_clzll((uint64_t)t);
    x=scaled(x,50-bits); y=scaled(y,50-bits);
    H n=x*x+y*y;
    H r=(H)1<<51;
    for(;;){
        H s=(r+n/r)/2;
        if(s>=r)break;
        r=s;
    }
    if(r*r<n)r++;
    CHECK(r*r>=n && (r-1)*(r-1)<n);
    *u=fit(x*PH/r); *v=fit(-y*PH/r);
}
API void support(Grid *g,L *a,uint64_t *out){
    H acc[6]={0};
    for(int i=0;i<g->count;i++){
        L *z=g->m[i].a;
        H x=0,y=0;
        for(int j=0;j<6;j+=2){
            x+=(H)a[j]*z[j]-(H)a[j+1]*z[j+1];
            y+=(H)a[j]*z[j+1]+(H)a[j+1]*z[j];
        }
        L u=0,v=0;
        phase(x,y,&u,&v);
        CHECK((H)u*u+(H)v*v<=(H)PH*PH);
        for(int j=0;j<6;j+=2){
            acc[j]+=(H)u*z[j]-(H)v*z[j+1];
            acc[j+1]+=(H)u*z[j+1]+(H)v*z[j];
        }
    }
    for(int k=0;k<6;k++)put(out+2*k,acc[k]);
    for(int k=0;k<3;k++)put(out+12+2*k,g->errors[k]);
}
/* Upper Darboux-type Bernstein integral of the positive part on [0,1].
   All averages use integer ceilings, including when both inputs are negative. */
static L half(L a,L b){ L t=a+b; return t/2+(t%2>0); }
static L area(L a,L b,L c,L d,L e,int depth){
    L h=mx(mx(mx(a,b),mx(c,d)),e),l=mn(mn(mn(a,b),mn(c,d)),e);
    if(h<=0)return 0;
    if(!depth||l>=0)return (plus(a)+plus(b)+plus(c)+plus(d)+plus(e)+4)/5;
    L f=half(a,b),g=half(b,c),i=half(c,d),j=half(d,e);
    L k=half(f,g),m=half(g,i),n=half(i,j),p=half(k,m),q=half(m,n),r=half(p,q);
    return half(area(a,f,k,p,r,depth-1),area(r,q,n,j,e,depth-1));
}
static H bound(Cell *c,L *q,L *var,int pol){
    /* q contains the signed coefficients for -T. */
    L top=0;
    for(int i=0;i<9;i++)top+=q[i]*(q[i]>=0?c->hi[i]:c->lo[i]);
    for(int i=0;i<3;i++)top+=var[i]*plus(c->hi[i]);
    if(top<=0)return 0;
    H total=0;
    for(int j=0;j<5;j++){
        L t[5],lo=INT64_MAX,hi=INT64_MIN;
        H coarse=0,signedsum=0;
        for(int k=0;k<5;k++){
            Coef *f=c->v+5*k+j;
            H b=0;
            for(int r=0;r<9;r++)b+=(H)q[r]*(f->p[r]+(q[r]>0));
            for(int r=0;r<3;r++)b+=(H)var[r]*plus(f->p[r]+1);
            L x=fit(ceilQ(b,UNIT*UNIT));
            t[k]=x;lo=mn(lo,x);hi=mx(hi,x);
            if(x>0)coarse+=(H)x*f->wt.b;
            else signedsum+=(H)x*f->wt.a;
        }
        signedsum+=coarse;
        if(pol && lo<0 && hi>0){
            H p=(H)c->peak[j]*area(t[0],t[1],t[2],t[3],t[4],8);
            H n=signedsum+(H)c->peak[j]*area(-t[0],-t[1],-t[2],-t[3],-t[4],8);
            if(p<coarse)coarse=p;
            if(n<coarse)coarse=n;
            CHECK(coarse>=0);
        }
        total+=coarse;
    }
    return total;
}
API void numerator(Grid *g,L *a,L *var,uint64_t *out){
    L q[9];
    for(int i=0;i<3;i++)q[i]=-(a[2*i]*a[2*i]+a[2*i+1]*a[2*i+1]);
    int m=3;
    for(int i=0;i<6;i+=2) for(int j=i+2;j<6;j+=2){
        q[m++]=-2*(a[i]*a[j]+a[i+1]*a[j+1]);
        q[m++]=2*(a[i]*a[j+1]-a[i+1]*a[j]);
    }
    H total=0;
    for(int j=0;j<g->count;j++)total+=bound(g->c+j,q,var,g->polar);
    put(out,total);
}
