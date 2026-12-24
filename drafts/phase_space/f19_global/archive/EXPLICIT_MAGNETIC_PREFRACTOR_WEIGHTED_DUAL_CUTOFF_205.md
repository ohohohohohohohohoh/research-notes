# Explicit tail-prefactor optimization for the redundant Gaussian reconstruction

This improves the numerical cutoff constants in REDUNDANCY_TWO_EXPLICIT_WEIGHTED_CUTOFF_AND_PHYSICAL_GRAM.md using the same previously proved physical magnetic-dilation and marker inequalities as EXPLICIT_MAGNETIC_TAIL_UPGRADE_AND_REDUNDANCY_TWO_EXPONENTIAL_CUTOFF.md. User's desired sharp endpoint remains open. All numerical thresholds below are fixed rational choices selected for this reconstruction objective, not estimates of S or numerical evidence of a counterexample.

## 1. A smaller rate with useful prefactor

Let $f$ be an actual attained optimizer, centered in absolute Husimi amplitude and normalized by $H=1$. Retain the established physical variance bound $E_\nu |r|^2<2104$ and exact Euler equation. In lab Bargmann $z=r/\sqrt2$, set
\[
 t=.23,\quad 0<\epsilon\le10^{-4},\quad
 s=(1+2\epsilon)^{-1/2},\ R=t/(2\epsilon),\
 \delta=(1-s)R<t/2,\quad h_s(z)=e^{\delta z}F(sz+\delta).
\]
Under the exact magnetic-dilation change $w=sz+\delta$, the normalized amplitude of $g=h_s/H(h_s)$ is $d\nu_\epsilon=Z_\epsilon^{-1}e^{t\Re w-\epsilon|w|^2}d\nu(w)$. Suppose $Z_\epsilon\ge200e^{61}$. On the output physical core $|r|\le374$ one has $|w|\le374/\sqrt2+.115$, so $t\Re w<61$ and $\nu_g\{|r|\le374\}\le.005$.

The already proved magnetic-dilation phase mismatch is
\[
1-\Re\ell_f(g)\le\tfrac23(\log s)^2(2+4\epsilon)
                         E_{\nu_\epsilon}|w-R|^2 .
\]
Put $Y=\epsilon(w-R)$. The tilt exponent equals $(t^2/4-|Y|^2)/\epsilon$. Split at $|Y|=.1152$. For $x\ge .1152^2=.01327104$ the function $x e^{(t^2/4-x)/\epsilon}$ is decreasing, since $x>\epsilon$. Its supremum is at most $.01327104\,e^{-.4604}<.009$ for the chosen epsilon range. Thus
\[
 E_{\nu_\epsilon}|Y|^2\le .01327104+.009/Z_\epsilon
                     <.01327204,\qquad
 \Re\ell_f(g)>1-\tfrac23(2.0004)(.01327204)>.9822.                \tag{1}
\]
Here $|\log s|\le\epsilon$; no conclusion about a divergent moment or rate beyond the claimed finite-prefactor bound is presupposed.

Use the actual Gaussian-marker bare-real-cross estimate with $q=.972$. Its parameters are $m=2/(1+q)$, $v=4q^2/(1-q^2)$ with $m^2<1.0287$ and $v<68.45$. The marker-center difference has law $K=U-U'+X$ where $U,U'$ have the physical absolute amplitude laws and $X\sim N(0,vI_2)$ is independent. If $|U|\le195,\ |U'|\ge374,\ |X|\le30$, then $|K|\ge149>147$. Hence
\[
 \Pr(|K|<147)\le2104/195^2+.005+\exp[-900/(2v)]<.0618.
\]
The same previously proved real-phase estimate and bare derivative bound apply to this actual normalized tilted state for arbitrary positive carrier cutoff. Using the independent constant $C<.770$, its derivative coefficient is
\[
        4 C m^2(4+8/(1-q^2))<472 .
\]
Since $2\sqrt2/\pi<.901$ and $\sqrt2-2\sqrt2/\pi<.515$, it follows that
\[
     \|\Re W(f,g)\|_1
       < .901(1.0287)+.515(1.0287)(.0618)+472/147^2
       < .9815 .                                                  \tag{2}
\]
The scalar RHS before the last truncation is less than .981442. All moment and kernel parameters are those of physical $r$, except the magnetic $t,\epsilon,w$ which explicitly use lab $z$. Euler $S\Re\ell_f(g)=\int\sigma\Re W(f,g)$ with $S\ge1$ contradicts (1)–(2). Thus the tilted integral is strictly below $200e^{61}$ at every specified positive epsilon; monotone convergence gives
\[
   E_\nu e^{.23\Re(e^{-i\theta}z)} \le 200e^{61}
       \quad\text{for each } \theta .
\]
Exploit 16 equally spaced directions and $.23\cos(\pi/16)>.225$ to conclude
\[
           E_\nu e^{.225|z|}\le3200 e^{61}.                       \tag{3}
\]
In physical variables this is rate $c=.225/\sqrt2$, NOT $.225$. It complements other established rate/prefactor pairs; no sharp rate is claimed.

## 2. Explicit whole-state redundant synthesis cutoff

Insert (3) in the exact inverse-theta weighted canonical synthesis from REDUNDANCY_TWO_EXPLICIT_WEIGHTED_CUTOFF_AND_PHYSICAL_GRAM.md. Its coefficient weight parameter is $\lambda=cL=.225\sqrt\pi$. For this value the two inverse series have $r_A<.009,\ r_B<.63$, checked by the first terms and a Gaussian ratio-bound on the remaining geometric tails. Thus the inverse multiplier factor, half included, is below $1/(2(.991)(.37))<1.364$. Magnetic submean on disjoint disks in each critical coset gives the raw coherent sample weighted coefficient bound per coset
\[
      \frac{8}{\pi}e^{\pi/8+\lambda}H m_c < 5.7H m_c,
               \qquad m_c=3200e^{61}.
\]
Combining both cosets, the full exact coefficient weighted norm is below $16H m_c< H e^{72}$. The stronger squared coefficient envelope remains $\sum_{j,m,n}|c_j(m,n)|^2\le H^2$ from the exact positive factorized real Zak frame denominator. Hence
\[
     H(f-f_N)\le H\,\exp[72-.225\sqrt\pi(N+1)].                   \tag{4}
\]
For the physical H-normalized optimizer taking $N=205$ makes the reconstruction error at most $10^{-3}/24$. The two finite arrays have $d=337842$ complex coefficients, and the physical Gram threshold reduction of the earlier note can allocate a further $10^{-3}/24$ H error with $R$ about 736 and $\tau$ about $6.4\cdot10^{-15}$. The retained dimension is at least $d(1-\tau)/5>67568$ by the actual Gram trace and row-sum bound. A single dense complex128 matrix of this minimum size occupies over 73 GB before work arrays or the huge family of auxiliary probability/sign choices. Structured spectral methods would require a further theorem rather than direct enumeration.

This is a smaller effective approximation radius, not its certification: even a positive tolerance cannot prove exact S=1 by checking finitely many states, and no uniform sign-sensitive PSD proof for the retained spaces has been obtained. The primary marker and dilation identities above were already audited in their stated domains; numerical parameter magnitudes are outward-rounded as shown.
