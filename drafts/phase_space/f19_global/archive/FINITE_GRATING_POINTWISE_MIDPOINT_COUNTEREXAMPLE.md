# A finite-frequency vacuum phase plate defeats a pointwise midpoint closure

Private F19 research. This is an explicit physical obstruction to a particular *pointwise* norm comparison, not a counterexample to the integrated Wigner–Husimi conjecture. It uses an exact single phase plate on vacuum, not a relaxed unphysical Bargmann function.

## 1. Exact slice equations for Gaussian-modulus input

Let $u(x)$ have modulus one, and put $f(x)=\pi^{-1/4}e^{-x^2/2}u(x)$. Use $\widehat v(p)=(2\pi)^{-1}\int e^{-ipy}v(y)\,dy$ and define
$$
 B_q(p)=\widehat{e^{-y^2}u(q+y)}(p),\qquad
 C_q(p)=\widehat{e^{-y^2}u(q+y)\overline{u(q-y)}}(p).
$$
With $h(q)=\|B_q\|_1$, $j(q)=\|C_q\|_1$, and $d\nu(q)=\pi^{-1/2}e^{-q^2}dq$, the exact normalized quantities are
$$
       H=\mathbb E_\nu h(q),\qquad J=\mathbb E_\nu j(q).
$$
Indeed the coherent window integral is
$A(q,p)=2\sqrt\pi e^{-q^2/4}e^{ipq/2}B_{q/2}(p)$
in a window convention $A(q,p)=\pi^{-1/4}\int e^{-x^2/2}f(q+x)e^{-ipx}dx$; the factor $dq\,dp/(4\pi)$ and $r=q/2$ then give $H$. Likewise $W_f(q,p)=(2/\sqrt\pi)e^{-q^2}C_q(2p)$ gives $J$.

A natural proposed sufficient route is to compare $j(q)$ with $h(q)^2$ on each midpoint, then control its variation in $q$ in the positive average. The proposed comparison fails already for a single finite phase grating.

## 2. An exact explicit failure, k=8 and t=e^{-16}

Take $u(x)=e^{it\sin(8x)}$ and write $k=8$, $t=e^{-16}$, $c=t/2$. At $q=0$ the phase is odd, so $j(0)=\|B_{2t}\|_1$ while $h(0)=\|B_t\|_1$, where $B_s=\widehat{e^{-y^2}e^{is\sin(ky)}}$. This Fourier function is real and has integral one, because the input is Hermitian in $y$ and equals one at $y=0$. Put $g(p)=e^{-p^2/4}/(2\sqrt\pi)$ (integral one) and $N(s)=\int(-B_s)_+\,dp$. Thus
$$
 B_s=g+\tfrac{s}{2}\big(g(p-k)-g(p+k)\big)+R_s,\qquad
 \|R_s\|_1\le s^2,\quad |s|\le1.
$$
The error bound follows by the exponential series in the Wiener algebra of $e^{is\sin ky}$: the Fourier coefficient $\ell^1$ norm of $\sin ky$ is 1, and the remainder norm is at most $e^{|s|}-1-|s|\le s^2$.

For $d>0$ let
$$
 L(d)=\int(d g(p+k)-g(p))_+\,dp,\quad a(d)=-k/2+(2/k)\log d.
$$
The positive part occurs exactly at $p<a(d)$. Direct differentiation gives $L'(d)=\int_{-\infty}^{a(d)+k}g(p)\,dp$ and
$$
 L''(d)=\frac{2g(a(d)+k)}{kd}.
$$
Since $2c=t=e^{-k^2/4}$, $a(d)+k=(2/k)\log(d/(2c))$. On $d\in[c,3c/2]$ this belongs to $[-2\log2/k,0]$ and $g(a+k)>1/5$. The convex increment satisfies
$$
\begin{aligned}
 L(2c)-2L(c)
 &=\int_c^{2c}[L'(v)-L'(v-c)]\,dv\\
 &\ge \tfrac c2 [L'(3c/2)-L'(c)]
 \ge\frac{c}{5k}\log(3/2)>\frac{c}{100},
\end{aligned}
$$
where $k=8$ and $\log(3/2)>2/5$. The added positive first-order lobe can only reduce the negative mass; its total subtraction on the would-be negative region for $s=2t$ is at most $t\int_{-\infty}^{-2k}g(p)dp\le t e^{-k^2}$ by the Gaussian Chernoff bound. Hence
$$
 N(t)\le L(c)+t^2\le t,\qquad
 N(2t)\ge L(2c)-t e^{-k^2}-4t^2.
$$
Finally
$$
\begin{aligned}
  j(0)-h(0)^2
  &=2N(2t)-4N(t)-4N(t)^2\\
  &>\frac{c}{50}-2t e^{-64}-16t^2
    =t(1/100-2e^{-64}-16e^{-16})>0.
\end{aligned}
$$
The numerical comparison uses only $e^{-16}<10^{-6}$ and $e^{-64}<10^{-6}$. It is strict at finite $k,t$ and, by $L^1$ continuity in $q$, on an open interval of midpoints. Physical signed reality of $C_q$, normalized unit wavefunction, and the Gaussian window all hold exactly. It disproves a universal midpoint-conditioned bound $j\le h^2$ even within Gaussian-start states.

## 3. Why global phase averaging, not pointwise comparison, can rescue this example

The same example has an exact asymptotic in the nontrivial overlap regime $k\to\infty$, $t=e^{-k^2/4}$. Put $\theta=kq$, and use the functions of §1. Uniformly in $\theta$,
$$
     h(q)=1+\tfrac12 t+o(t),\qquad
     j(q)=1+t|\cos\theta|+o(t).
$$
For the first formula write
$$
  B_q(p)=g(p)+t\big(z_+g(p-k)+z_-g(p+k)\big)+O_{L^1}(t^2),
  \quad z_+=e^{i\theta}/2,\quad z_-=-e^{-i\theta}/2.
$$
Split $p\ge0$ and $p<0$: on each half-line the opposite sideband costs $o(t)$ in $L^1$. In the positive half-line change to $w=p-k$. The ratio $g(p)/(t g(w))=e^{-kw/2}$ tends to zero for $w>0$ and infinity for $w<0$. The convexity remainder at $g(p)$,
$$
   |g(p)+t z_+g(w)|-g(p)-t\Re(z_+)g(w),
$$
is bounded between zero and $2t|z_+|g(w)$. Dividing by $t$ gives a dominated limit equal to $(|z_+|-\Re z_+)g(w)$ for $w>0$ and zero for $w<0$. On the negative half-line the corresponding limit is $(|z_-|-\Re z_-)g(w)$ for $w<0$. Uniformity for all $|z_\pm|\le1/2$ follows from uniform Lipschitz continuity of the remainders in $z$ and compactness. Each half Gaussian has mass $1/2$, and $\Re(z_++z_-)=0$, giving $1/2$ as claimed.

For $C_q$ the phase difference equals $2t\cos\theta\,\sin(ky)$ exactly. Repeat the first-order expansion with sideband weights $z_\pm=\pm\cos\theta$ instead; the same remainder argument gives $|\cos\theta|$. Since the Gaussian average of $|\cos(kq)|$ tends to its uniform circular mean $2/\pi$ (Fourier approximation, or elementary oscillatory averaging), we obtain
$$
 \frac{J}{H^2}
   =1-\left(1-\frac{2}{\pi}\right)e^{-k^2/4}+o(e^{-k^2/4}).
$$
In particular the family containing the explicit local counterexample has no proven integrated violation: asymptotically the compensation away from the special phase dominates. This last statement is intentionally an asymptotic, not a rigorous claim of $J/H^2<1$ at the specific finite $k=8$.

## 4. Precise remaining issue

For a general periodic phase mask, the odd part of its local phase enters $C_q$ doubled while the even part disappears entirely. Both the odd and the even parts affect $B_q$ coherently. A global proof needs to compare the doubled-odd Fourier negative mass with the combined complex-amplitude excess after averaging over $q$ and controlling the squared positive norm. Neither an inequality at each conditioned midpoint nor a frequency-separated packet argument supplies that cancellation. The failure in §2 does not imply failure of the desired integrated inequality, and the particular compensation in §3 is not an invariant under arbitrary subsequent mixed-quadrature masks. A genuine closure under all eight fixed gates remains the main missing step.
