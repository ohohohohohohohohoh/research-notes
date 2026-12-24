# All-vector sharp-side exclusion for two oppositely squeezed packets

**2026-12-24; F19 original ratio, analytical subfamily bound.** The reference window in H is the fixed laboratory vacuum and [Q,P]=i. Write J=int |pi W_f(r)| d^2r/pi and H=int |<r|f>| d^2r/(4pi), so J=H^2=1 on a normalized vacuum. All inequalities below are homogeneous: f need not have Hilbert norm one.

**Proposition.** Let g_r,g_-r be centered pure one-mode squeezed vacua of opposite squeezing along the same pair of laboratory axes, with position wavefunction widths e^r and e^-r, respectively. Allow any common passive rotation, any two Weyl translations, and all complex coefficients:
    f=z1 D(d1)g_r + z2 D(d2)g_-r.
For exp(r)>=6 and f nonzero, **J(f)<H(f)^2**. This is a bound on every vector in each of these two-dimensional physical spans, not just the average over a Gaussian ensemble and not merely an exclusion from stationary states. No large separation assumption. The threshold is sufficient, not claimed best. The proof gives a uniform multiplicative gap.

## 1. A coherent L1 lower bound uniform in arbitrary displaced centers, phases and weights

Put c=cosh(r), x=|z1|, y=|z2|. The coherent-overlap moduli of each packet integrated with d^2r/(4pi) have total mass h=sqrt(c). Their normalized densities p,q (with respect to Lebesgue measure) are real two-dimensional Gaussians with means d1,d2 and respective covariance matrices A=diag(1+e^(2r),1+e^(-2r)), B=diag(1+e^(-2r),1+e^(2r)). For example the centered first modulus is c^(-1/2) exp[-rvec^T A^-1 rvec/2], and sqrt(det A)=2c. Translation and a common rotation do not change the norms.

The reverse triangle bound gives H(f)>= h[x+y-2 int min(xp,yq)]. At each positive layer u, the two superlevel sets of xp and yq are translated origin-symmetric ellipses (or empty). For two centered ellipses E,F and relative displacement d, let K=E intersect (F+d). Then (K-K)/2 is included in E intersect F by symmetry and convexity. The planar Brunn--Minkowski inequality gives |(K-K)/2| >= |K|. Layer integration therefore proves int min(xp,yq) is at most its value for coincident centers, for every x,y separately. No assumption on the alignment of the two displacement vectors with the squeezed axes has been made.

At coincident centers the two normalized densities are interchanged by swapping the two coordinates. The functional int min(vp,(1-v)q) is concave and invariant under v -> 1-v, hence is maximal at v=1/2. At equal weights, p<=q iff |Q|<=|P|, up to a null set. If (Q,P) has law p, the probability of this cone is (2/pi) atan(e^-r), since Q/sigma_Q and P/sigma_P are independent standard normals and sigma_P/sigma_Q=e^-r. Therefore int min(p,q)=(4/pi)atan(e^-r). This proves, uniformly,
    H(f) >= sqrt(c) (x+y) T_r,       T_r=1-(4/pi)atan(e^-r).       (1)

## 2. True Wigner interference bound including ALL relative phases and offsets

Write k=sqrt(cosh(2r)), D=cosh(2r), b=tanh(2r). The auto-Wigners have positive sign and J=1. In canonical coordinates the centered cross symbol pi W(g_r,g_-r) equals
    D^(-1/2) exp[-(q^2+p^2)/D] exp[+/- 2i b q p],
up to a constant phase, as follows by integrating the product of the two normalized real Gaussian wavefunctions in the Wigner definition. In detail, writing their quadratic position exponents with A=e^(-2r), B=e^(2r), the product at q+s/2 and q-s/2 is proportional to exp[-(A+B)q^2/2-(A-B)qs/2-(A+B)s^2/8]; its Gaussian Fourier integral gives the stated phase and envelope. Its absolute mass in d^2r/pi is k. Weyl translations displace the envelope to (d1+d2)/2 and multiply the shifted cross symbol by an affine phase. After recentering, the normalized modulus law has independent coordinates Q,P, each N(0,D/2). An overall coefficient phase and both displacements simply make the interference cosine's argument
    phi = +/- 2b QP + L Q + M P + phi0,
for arbitrary real L,M,phi0.

For each n>=1 let s2=D/2, lambda=+/-4 n b, l=2nL and m=2nM. Gaussian integration yields
    |E exp[i(lambda QP+lQ+mP)]|
    = exp[-s2(l^2+m^2)/(2(1+lambda^2 s2^2))]/sqrt(1+lambda^2 s2^2)
    <= 1/sqrt(1+4n^2 sinh(2r)^2).
This explicit damping is the reason arbitrary linear carriers cannot cancel the quadratic chirp in the weighted average. Using the absolutely convergent cosine series for |cos t| (constant term 2/pi and nth coefficient of absolute size 4/[pi(4n^2-1)]), together with sum_{n>=1}1/(4n^2-1)=1/2, gives
    E |cos phi| <= C_r=(2/pi)[1+1/sqrt(1+4sinh(2r)^2)].              (2)
One may replace C_r by min(1,C_r). Integrating the actual absolute Wigner using the triangle inequality only after keeping the real interference yields
    J(f) <= x^2+y^2+2xy k C_r
         <= (x+y)^2 max(1,(1+k C_r)/2).                              (3)

## 3. Exact uniform threshold

At r>=ln(6), c>=37/12, k C_r>1 (already k>4 and C_r>=2/pi). Divide the coefficient in (3) by c, put v=1/c, and use k/c=sqrt(2-v^2):
    (1+k C_r)/(2c)
     = [v+C_r sqrt(2-v^2)]/2.
Here v decreases with r, C_r decreases with r, and the last expression increases with v on 0<=v<=12/37 even at C_r=1, since 1-C_r v/sqrt(2-v^2)>0 (C_r<1 throughout this range). Thus it is maximal at r=ln(6); the LHS factor T_r^2 in (1) is minimal there. For purely rational bounds use pi>157/50, atan(1/6)<=1/6, sinh(2 ln 6)=1295/72, and sqrt(2-(12/37)^2)<1377/1000 (by squaring). These imply
    T_r^2 >= (1-4/[6(157/50)])^2 > 620/1000,
    (1+k C_r)/(2c)
         <= (1/2)[12/37 + (2/(157/50))(1+36/1295)(1377/1000)]
          < 613/1000.
It follows in particular that J(f)/H(f)^2 < 613/620 < 1. No sampled numbers or tail truncations enter these inequalities.

## Independent checks and limitations

* x=0 or y=0 gives exactly J/H^2=sech r; estimates were deliberately made uniform also for destructive cancellation at x=y. Packet norms and phases can differ without changing the conclusion.
* Opposite centered Wigner ellipses had appeared in a derivative-score/separation obstruction; the present statement instead controls every finite displacement, phase and coefficient of the original pure state. An exclusion of these packets as stationary points alone would not imply this ratio bound.
* This does not constrain every single-mode state or every pair of Gaussian covariances, does not establish optimal onset in r, and does not lower the current all-state upper bound. No counterexample is claimed.
