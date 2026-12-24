function build(packets,h,L,stagger=0){const pi=Math.PI;const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], sc=(a,t)=>[t*a[0],t*a[1]], div=(a,b)=>sc(mul(a,[b[0],-b[1]]),1/(b[0]**2+b[1]**2)),lg=a=>[Math.log(Math.hypot(...a)),Math.atan2(a[1],a[0])];
function qfit(f){let o=f(0,0),a=f(1,0),b=f(0,1),A=f(-1,0),B=f(0,-1),v=f(1,1);return [o,sc(add(a,sc(A,-1)),.5),sc(add(b,sc(B,-1)),.5),add(sc(add(a,A),.5),sc(o,-1)),add(add(v,o),sc(add(a,b),-1)),add(sc(add(b,B),.5),sc(o,-1))]}
function ev(t,x,p){let [a,b,c,d,e,f]=t;return [a[0]+x*(b[0]+x*d[0]+p*e[0])+p*(c[0]+p*f[0]),a[1]+x*(b[1]+x*d[1]+p*e[1])+p*(c[1]+p*f[1])]}
let hu=packets.map(([u,v,X,P])=>qfit((x,p)=>{let q=[u,v],S=[1+u,v],B=add([x,P-p],sc(q,X));return add(add([Math.log(u)/4-x*x/2,0],sc(q,-X*X/2)),add(sc(lg(sc(S,.5)),-.5),sc(div(mul(B,B),S),.5)))}));
let wi=[];for(let j=0;j<packets.length;j++)for(let k=0;k<=j;k++){let [u,v,X,P]=packets[j],[U,V,Y,Q]=packets[k],q=[u,v],s=[U,-V],S=sc(add(q,s),.5);wi.push([j,k,qfit((x,p)=>{let B=add(add(sc(q,-(x-X)),sc(s,x-Y)),[0,P+Q-2*p]),C=add(add(sc(q,-((x-X)**2)/2),sc(s,-((x-Y)**2)/2)),[(Math.log(u*U))/4,(P-Q)*x]);return add(add(C,sc(lg(S),-.5)),sc(div(mul(B,B),S),.25))})])}

  let N=Math.ceil(L/h),n=(2*N+1)**2,m=packets.length,K=wi.length,R=new Float64Array(n*m),I=new Float64Array(n*m),W=new Float64Array(n*K),V=new Float64Array(n*K),pair=wi.map(([j,k])=>[j,k]),t=-1;
  for(let i=-N;i<=N;i++)for(let j=-N;j<=N;j++){t++;let x=(i+stagger)*h,p=(j+stagger*.7)*h;
    for(let k=0;k<m;k++){let [re,im]=ev(hu[k],x,p),s=Math.exp(re);R[k*n+t]=s*Math.cos(im);I[k*n+t]=s*Math.sin(im)}
    for(let k=0;k<K;k++){let [re,im]=ev(wi[k][2],x,p),s=Math.exp(re);W[k*n+t]=s*Math.cos(im);V[k*n+t]=s*Math.sin(im)}}
 return {N,n,m,h,R,I,W,V,pair};}
function objective(K,c,alpha=0.92){const {N,n,m,h,R,I,W,V,pair}=K; let avg=new Float64Array(n),rar=new Float64Array(n),iar=new Float64Array(n);for(let j=0;j<m;j++){let [a,b]=c[j],i=j*n;for(let t=0;t<n;t++,i++){rar[t]+=a*R[i]-b*I[i];iar[t]+=a*I[i]+b*R[i]}}
for(let l=0;l<pair.length;l++){let [j,k]=pair[l],a=c[j][0]*c[k][0]+c[j][1]*c[k][1],b=-c[j][0]*c[k][1]+c[j][1]*c[k][0],f=j===k?1:2,i=l*n; a*=f;b*=f;for(let t=0;t<n;t++,i++)avg[t]+=a*W[i]-b*V[i]}
let sa=0,sw=0,tr=0,hm=0,trh=0;for(let i=0;i<n;i++){let abs2=rar[i]*rar[i]+iar[i]*iar[i];sa+=Math.sqrt(abs2);trh+=abs2;hm=Math.max(hm,abs2);sw+=Math.abs(avg[i]);tr+=avg[i]}
sa*=h*h/(4*Math.PI);sw*=h*h/Math.PI;tr*=h*h/Math.PI;trh*=h*h/(2*Math.PI);let ratio=sw/sa**2,peak=hm/tr;return {ratio,peak,rawScore:ratio-3*Math.max(peak-alpha,0),traceCheck:Math.abs(tr/trh-1),relativeExcess:sa**2/tr-1};}
function shape(s,theta,x,p){let t=Math.tanh(s),ang=theta*2,k=t*Math.cos(ang),l=t*Math.sin(ang),d=(1-k)**2+l*l;return [(1-t*t)/d,2*l/d,x,p]}
function collection(m,ix){let out=[];for(let j=0;j<m;j++){let theta=2*Math.PI*j/m,delta=.17*Math.sin(ix+5*j),rr=.5+.32*ix+.24*Math.cos(3*j+ix),x=(rr*Math.cos(theta)+.25*Math.sin(ix+1.5*j)),y=rr*Math.sin(theta);let s=.22+.19*(ix%3)+.23*Math.sin(theta+1.1*ix);out.push(shape(s,theta*(.62+.28*(ix%3))+delta,x,y))}return out}
function opt(K,reps,ns,seed,c0=null){let a=seed>>>0,rand=()=>((a=(Math.imul(a,1664525)+1013904223)>>>0)/4294967296),all=[];for(let j=0;j<reps;j++){let c=j===0&&c0?c0.map(x=>x.slice()):Array.from({length:K.m},()=>[2*rand()-1,2*rand()-1]),res=objective(K,c);
for(let i=0;i<ns;i++){let k=Math.floor(K.m*rand()),candidate=c.map(x=>[...x]),step=.60*(1-i/ns)+.05;candidate[k][0]+=(rand()*2-1)*step;candidate[k][1]+=(rand()*2-1)*step;let norm=Math.sqrt(candidate.reduce((v,x)=>v+x[0]**2+x[1]**2,0));for(let cc of candidate){cc[0]/=norm;cc[1]/=norm}let v=objective(K,candidate);if(v.rawScore>res.rawScore){res=v;c=candidate}}
all.push({c,...res})}all.sort((x,y)=>y.rawScore-x.rawScore);return all[0]}
function geomOpt(rows){let out=[];for(let a of rows){let qs=a.packets.map(q=>q.slice()),cs=a.c.map(q=>q.slice()),state=(7719+31*a.ix)>>>0,ran=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296),K=build(qs,.28,8),v=objective(K,cs);for(let j=0;j<50;j++){let k=Math.floor(ran()*qs.length),g=qs.map(q=>q.slice());let field=Math.floor(ran()*4),step=.36*(1-j/50)+.045;if(field===0)g[k][0]*=Math.exp((2*ran()-1)*step);else g[k][field]+=(2*ran()-1)*step*(field===1?1.5:1);let B=build(g,.28,8),newV;if(j%5===0){let co=opt(B,1,14,3039+5*j+a.ix,cs);newV=co;if(co.rawScore>v.rawScore){qs=g;cs=co.c;v=co}}else {newV=objective(B,cs);if(newV.rawScore>v.rawScore){qs=g;v=newV}}}out.push({ix:a.ix,packets:qs,c:cs,...v})}return out}

// Shape = (Re a, Im a, X, P), f(x)=(Re(a)/pi)^1/4 exp(-a*(x-X)^2/2+iP*x).
// W and Q both use Lebesgue dxdp; W=1/pi int f(x+y)conj(f(x-y))exp(-2ipy)dy.
// For discoverable counterexamples only, the sampled max coherent fidelity > .92 is penalized.
// No radial/window/mesh interval enclosures and no claims of domain coverage.
function run(){let coarse=[];for(let ix=0;ix<8;ix++){let m=[3,4,5,6,7,8,4,6][ix],packets=collection(m,ix),K=build(packets,.30,7.5),v=opt(K,3,70,192237+ix);coarse.push({ix,packets,...v})}
let geom=geomOpt(coarse.slice().sort((a,b)=>b.rawScore-a.rawScore).slice(0,5));let rows=[...coarse.map(a=>({...a,type:'c'})),...geom.map(a=>({...a,type:'g'}))].sort((a,b)=>b.rawScore-a.rawScore);
for(let a of rows){a.ref=objective(build(a.packets,.12,12,.263),a.c);if(a.ref.ratio>.94)a.high=objective(build(a.packets,.07,13,.71),a.c)}return rows}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run(),null,2))