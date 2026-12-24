function fac(n){let x=1n;for(let i=2;i<=n;i++)x*=BigInt(i);return x}
function cell(n,M=16){let m=n/2,K=2*n,D=1n<<512n,B=BigInt(M),C=Array.from({length:K+1},()=>[]);for(let i=0;i<=K;i++){C[i][0]=C[i][i]=1n;for(let j=1;j<i;j++)C[i][j]=C[i-1][j-1]+C[i-1][j]}
const ch=(i,j)=>j<0||j>i?0n:C[i][j];const f=fac(n),A=(4n**BigInt(m))*fac(m)**2n;let budget=[];for(let j=0;j<=n;j++){let z=0n;for(let i=0;i<=j;i++)z+=ch(j,i)*ch(m,i)*ch(m,j-i);budget.push(A*z-f*(2n**BigInt(j))*ch(n,j))}
if(budget.some(v=>v<0n))throw Error("coeff");
let h=2n*B,den=fac(8)*h**8n, num=0n;for(let j=0;j<=8;j++)num+=fac(8)/fac(j)*h**BigInt(8-j);let q=(D*den+num-1n)/num,E=D;
let p=Array.from({length:n+1},(_,j)=>(j%2?-1n:1n)*f*ch(n,j)/fac(j)*B**BigInt(n-j)),sums=Array(K+1).fill(0n);
for(let i=0;i<4*n*M;i++){let b=p[0];for(let j=1;j<=n;j++)if(p[j]<0n)b+=p[j];if(b<0n){let g=-b*E;for(let k=0;k<=K;k++){sums[k]+=g;g*=BigInt(i+1)}}
let np=Array(n+1).fill(0n);for(let j=0;j<=n;j++)for(let l=j;l<=n;l++)np[j]+=ch(l,j)*p[l];p=np;E=(E*q+D-1n)/D}
let worst=0,at=0;for(let k=0;k<=K;k++){let b=0n;for(let j=0;j<=Math.min(k,n);j++)b+=budget[j]*ch(k,j);let d=D*B**BigInt(n+k+1)*2n**BigInt(k+1)*fac(k)*b;let r=Number(20000000n*sums[k]/d)/10000000;if(r>worst){worst=r;at=k}if(2n*sums[k]>=d)return {n,M,pass:false,worst,at}}return {n,M,pass:true,worst,at}}
for(let n=2;n<=32;n+=2){const result=cell(n,16); if(!result.pass)throw Error(JSON.stringify(result)); console.log(result)}
