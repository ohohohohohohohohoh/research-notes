# Even photon-added coherent states: a general conditional inequality and finite exact proofs

December 23, 2026. Nonzero P=(z−a)^n, all complex a, even n. This class is, up to physical displacement, n-photon-added coherent states. Sharp F19 strict inequality certified for n=2,4,…,32 with the integer code below; not all n and not all states. No novelty claim.

Set n=2m, s=|a|²/2. As in the quadratic note H²=(2^m m!)² L_m(−s)² and N=n! L_n(−2s). The Weyl polynomial is n! L_n(x) at x=|G−a|²; conditional on K~Poisson(s), x|K=k~Gamma(k+1,scale 2). Define B_j=Σ_i binom(j,i)binom(m,i)binom(m,j−i) and b_j=(2^m m!)²B_j−n! 2^j binom(n,j). Then H²−N=E Σ_j b_j binom(K,j) (Poisson factorial moments). All b_j≥0 independently of cutoff: with p_j(i)=2^{−j}binom(j,i), (2^m m!)² B_j/[n!2^j binom(n,j)] equals Σ_i p_j(i)^2 p_{n−j}(m−i)/p_n(m)^2 ≥1 by Cauchy-Schwarz with these nonnegative weights and binomial convolution. The conditional reserve Σ b_j binom(k,j) is therefore increasing in k. The strict F19 inequality follows if twice the Gamma(k+1,2) mean of (−n! L_n(x))_+ is less than this reserve for k=0,…,2n. Why this is finite: Laguerre zeros lie in [0,4n] by Gershgorin applied to its standard n×n Jacobi recurrence with diagonal 2i+1 and off-diagonal i+1 (i starting at 0). L_n is positive outside since n even. Also gamma density g_{k+1}(x)/g_k(x)=x/[2(k+1)]<1 on that support for k≥2n, so the conditional remainder only decreases.

The following JS/RHS **integer-only** verifier checks every k in this finite window by subdividing [0,4n] at interval width 1/M. On cell x=(i+t)/M, t∈[0,1], Taylor coefficients of M^n n!L_n((i+t)/M) are integers, so constant coefficient plus all negative higher coefficients is a lower bound. exp(−i/(2M)) bounded from above by successively multiplying by a dyadically rounded reciprocal of the eighth-degree positive Taylor sum of exp(1/(2M)); round upwards each step. x^k bounded by right endpoint. All acceptance comparisons pure BigInt; decimals/worst ratio diagnostic only. 2…32 all pass M=16, worst diagnostic <0.769. This scales but has not been proved for unbounded even n.

```javascript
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
```
