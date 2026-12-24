// Floating-point cross-check only; never an interval certificate. Run using node verify.js
const pi=Math.PI;
function f19(n,c,du=0.04,nt=160){
 const J=c.length-1,Norm=Math.sqrt(c.reduce((s,[r,i])=>s+r*r+i*i,0));c=c.map(([r,i])=>[r/Norm,i/Norm]);
 const trig=Array.from({length:nt},(_,a)=> Array.from({length:J+1},(_,l)=>[Math.cos(2*pi*l*(a+.37)/nt),Math.sin(2*pi*l*(a+.37)/nt)])); 
 const nfact=[0];for(let j=1;j<=n+J;j++)nfact[j]=nfact[j-1]+Math.log(j);
 let w=0,H=0;
 for(let s=0,u=du/2;u<4*(n+J+1)+24*Math.cbrt(n+J+1)+60;s++,u=(s+.5)*du){
  const h=Array.from({length:J+1},()=>[0,0]);
  for(let l=0;l<=J;l++){
   let prev=0,curr=Math.exp((-u+l*Math.log(u)-nfact[l])/2);
   for(let m=0;m<=n+J-l;m++){if(m>=n){const j=m-n,k=j+l,[a,b]=c[j],[p,q]=c[k],v=curr*(m%2?-1:1)*(l===0?1:2);
    h[l][0]+=v*(a*p+b*q);h[l][1]+=v*(a*q-b*p);}
    const nx=((2*m+l+1-u)*curr-Math.sqrt(m*(m+l))*prev)/Math.sqrt((m+1)*(m+l+1));
    prev=curr;curr=nx;
   }
  }
  let aw=0;for(const t of trig){let z=0;for(let l=0;l<=J;l++)z+=h[l][0]*t[l][0]-h[l][1]*t[l][1];aw+=Math.abs(z);} w+=du*.5*aw/nt;
 }
 const dv=.06;for(let v=dv/2;v<Math.max(65,n*.5+23*Math.sqrt(n+J+1)+60);v+=dv){
  let vj=c.map((el,j)=>Math.exp(-v+.5*((n+j)*Math.log(2*v)-nfact[n+j])));
  let ah=0;for(const t of trig){let p=0,q=0;for(let j=0;j<=J;j++){const [a,b]=c[j],[C,S]=t[j];p+=vj[j]*(a*C-b*S);q+=vj[j]*(b*C+a*S);}ah+=Math.hypot(p,q);} H+=dv*ah/nt;
 }return {n,W:w,B:H*H,R:w/(H*H)};
}
function asym(c,M=1536){const J=c.length-1;let f=[],mu=0;for(let a=0;a<M;a++){let p=0,q=0;for(let j=0;j<=J;j++){const x=2*pi*a*j/M,[r,s]=c[j];p+=r*Math.cos(x)-s*Math.sin(x);q+=r*Math.sin(x)+s*Math.cos(x);}f[a]=Math.hypot(p,q);mu+=f[a]/M;}
 let w=0;for(let d=0;d<M;d++){let t=0;for(let a=0;a<M;a++)t+=f[a]*f[(a+d)%M]/M;w+=Math.sqrt(Math.abs(Math.sin(2*pi*d/M)))*t/M;}
 return 2*Math.sqrt(2)/pi*w/(mu*mu);
}
const cases=[
 {name:"Fock state", c:[[1,0]], ns:[5,20,50,100,200]},
 {name:"Mixed phase four neighbors",c:[[1,0],[0,1],[-.7,0],[.4,.6]],ns:[5,20,50,100,200]},
 {name:"Mixed phase five neighbors",c:[[1,0],[.25,.2],[2,0],[.13,-.2],[1,0]],ns:[8,32,80,180]}
];
for (const a of cases){ console.log(a.name,"asym approx",asym(a.c,3072)); for (const n of a.ns)console.log(JSON.stringify(f19(n,a.c,.04,128))); }
