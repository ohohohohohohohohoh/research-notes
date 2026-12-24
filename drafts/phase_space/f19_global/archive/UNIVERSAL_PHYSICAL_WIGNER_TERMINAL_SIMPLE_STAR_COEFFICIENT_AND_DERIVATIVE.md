# Universal physical near-half-loss Wigner excess and derivative: exact simple-star coefficient

24 Dec 2026. Private F19 one-mode theorem. In contrast with earlier restrictions to Sobolev H² or finitely many simple stars, the following proves the exact original Wigner-side terminal coefficient and its derivative for **every nonzero pure Hilbert-space state**, with no localization, finite stellar-rank, finite-H or separated-zero assumption. For finite-H states the previously audited Fourier denominator identity then gives the universal terminal ratio and derivative ratio zero for every noncoherent state. This does not prove the intermediate generator sign or the original endpoint 1.

## 1. Physical symbols and exact normalization

Use coherent label z=(q+ip)/sqrt(2) in physical quadratures (reverse imaginary coordinate if using the conjugated Bargmann convention). dm=d²z/pi=dr_phys/(2pi). Let q_n(z)=|<n|D(-z)f>|² for n=0,1,..., M=||f||². Thus ∑q_n(z)=M pointwise and int q_n dm=M for each n by the usual Moyal/displaced-window resolution. The analytic Bargmann F satisfies p=√q_0=e^(-|z|²/2)|F(z)|. For 0<s<1 set
    B_s(z)=sum_(n>=0) (-s)^n q_n(z),
    L(s)=int [-B_s]_+ dm.
This series converges absolutely pointwise and in L1, as do all fixed s derivatives on compact subintervals of (0,1).

Let τ_s=(1-s)/(4(1+s)), d_s=1+4τ_s=2/(1+s). Let W be the physical unit-width vacuum convention (W_vac(r)=exp(-|r|²)/pi), P_τ=exp(τΔ) with physical real Laplacian. The exact half-loss approach is
    (P_(τ_s) W_f)(r_phys)=B_s(z)/(pi d_s).
To verify, at the origin the Gaussian-averaged displaced parity is diagonal by rotations. For |n> its Wigner value is exp(-|r|²)(-1)^n L_n(2|r|²)/pi. Radial Gaussian convolution at zero gives (1/(4πτ)) times (-1)^n int_0^∞ exp[-(1+1/(4τ))x]L_n(2x) dx, which by the finite Laguerre Laplace sum equals
    (1/(pi(1+4τ))) [-(1-4τ)/(1+4τ)]^n.
Translation covariance at any r and weak integration of the uniformly bounded parity give the stated equality for all Hilbert f, not just finite Fock. For 0<s<1 it is integrable by ∑s^n∫q_n<∞. Its signed integral is M by ∫B_s=M/(1+s). Define
    Y(s)=||P_(τ_s)W_f||_1-M=2(1+s)L(s).
Indeed physical dr=2pi dm and twice the negative part accounts for 4/d_s=2(1+s). In the established physical Gaussian instrument A_r, Y(s)=A_(sqrt(s))(J-M) for finite-H states, by the audited original pure-loss heat identity.

Define the actual simple-star strength
    C_f=sum_{ζ: F(ζ)=0, F'(ζ)≠0} exp(-|ζ|²)|F'(ζ)|² .
We will prove C_f finite with an absolute uniform bound C_f<=C M, and
    lim_(s->0+) L'(s)/s=C_f,
    lim_(s->0+) L(s)/s²=C_f/2,
    Y(s)=C_f s²+o_f(s²),  Y'(s)=2C_f s+o_f(s).
These include C_f=0. The exponent s=r² gives the original r^-4 terminal coefficient C_f, not a coefficient for any relaxed amplitude.

## 2. Uniform holomorphic small-ball lemma (no bounded zero-count assumption)

Let G be nonconstant holomorphic on a neighborhood of the closed disk |v|<=6, B=sup_(|v|<=6)|G(v)|, m=sup_(|v|<=1)|G'(v)|>0. Then m<=B by Cauchy on a radius-one circle centered in the unit disk. For 0<ε<=1,
    int_{|v|<=1, |G(v)|<=ε|G'(v)|} |G'(v)|² dm(v)
         <= C_* ε² B²,   C_* = log(4)/log(4/3).
For each target w with |w|<=ε m, Cauchy's derivative bound for G-w on a radius-1/2 circle about a maximum-derivative point in |v|<=1 gives some v_1 with |v_1|<=3/2 and |G(v_1)-w|>=m/2. Every preimage of w in the unit disk lies within radius 3 of v_1, and Jensen about v_1 with radius 4 bounds its number (including multiplicity) by log(4B/m)/log(4/3), since that outer disk is contained in |v|<=6 and |G-w|<=2B. If necessary take radii increasing to 4 and avoiding zeros, which yields the same inequality. The real area formula for the holomorphic map G has Jacobian |G'|². The domain in the displayed integral maps into |w|<=εm, so the integral is at most ε² m² log(4B/m)/log(4/3). For 0<m/B<=1 the function x² log(4/x) increases to log 4, proving the result. If m=0, the integral is zero by constancy. This accounts for arbitrary tightly clustered or many zeros without bounding their raw number uniformly.

## 3. Weyl re-centering, summable local budgets, and a negative-set split

For lattice centers a=m+in (integers), partition the plane into unit squares Q_a centered at a, contained in D_1(a). Put
    G_a(v)=exp(-|a|²/2-conj(a)v) F(a+v),
    B_a=sup_(|v|<=6)|G_a(v)|.
In this chart |G_a(v)|²=e^(|v|²)q_0(a+v), and
    q_1(a+v)=e^(-|v|²)|G_a'(v)-conj(v)G_a(v)|².
These follow from the genuine displacement composition, up to its scalar unit phase. The squared holomorphic submean on unit disks about any |v|<=6 gives
    B_a²<=e^49 int_(|z-a|<=7) q_0(z) dm(z).
At most 256 of these disks can cover any point (count integer centers in the surrounding side-14 square). Consequently ∑_a B_a²<=256 e^49 M, and their tail sum tends to zero. More explicitly ∑_|a|>R B_a²<=256 e^49 int_|z|>R-7 q_0 dm. No exponential envelope is used.

For s<=1/32, on Q_a with q_0<=2s q_1, one has
    |G_a(v)|<=2 sqrt(s)|G_a'(v)|, q_1<=4|G_a'(v)|² .
Indeed move the |v|√(2s)|G_a| term to the left in the triangle inequality, using |v|<=1 and √(2s)<=1/4. The lemma with ε=2√s gives
    int_(Q_a ∩ {q_0<=2s q_1}) q_1 dm <=16 C_* s B_a².        (1)
Thus the entire first-window small-ball mass is O(s M), with a uniformly vanishing tail after division by s.

Write R_o(s,z)=∑_(odd n>=3) s^n q_n(z), whose integral is s³ M/(1-s²). Let E_s={B_s<0}. On E_s, q_0-s q_1<R_o, since the even terms are nonnegative. In particular on E_s∩{q_0>2s q_1} one has q_1<R_o/s. Therefore
    int_(E_s ∩ {q_0>2s q_1}) q_1 dm <= s² M/(1-s²).        (2)
Combining (1),(2) proves int_Es q_1=O(sM), and
    L(s)<=s int_Es q_1+int R_o=O(s² M)
uniformly. Notice that replacing a rank-one Husimi field by an arbitrary nonnegative smooth density would not justify (1).

## 4. Exact limiting negative-set first-window mass

We claim
    lim_(s->0+) (1/s) int_Es q_1 dm = C_f.                  (3)
On a fixed closed disk with root-free boundary, there are finitely many stars. Off disjoint small neighborhoods of these roots, q_0>0 with a positive compact lower bound and B_s→q_0 uniformly since |B_s-q_0|<=s M. Thus such regions eventually do not meet E_s. The part in (2) is globally o(s) and can be discarded in (3).

At a root ζ of order k>=1, its displaced G_ζ(v)=c v^k+O(v^(k+1)), c≠0. Within a sufficiently small fixed disk, q_0 is bounded below by a positive multiple of |v|^(2k), q_1 bounded above by a multiple of |v|^(2k-2). Intersection with q_0<=2s q_1 is contained in a disk |v|<=C_ζ√s. For k>=2 its q_1 mass divided by s is O_ζ(s^(k-1))->0.

At a simple root, put c=G_ζ'(0)=e^(-|ζ|²/2)F'(ζ) and v=√s y. On bounded y disks,
    q_0(ζ+√s y)/s -> |c|² |y|²,
    q_1(ζ+√s y) -> |c|²,
    B_s(ζ+√s y)/s -> |c|² (|y|²-1)
uniformly. The higher terms bound uses ∑_(n>=2)s^n q_n<=s² M. The small-ball condition q_0<=2s q_1 asymptotically contains the limiting unit negative disk. It restricts the scaled variables to a fixed bounded disk, as just proved. Boundaries |y|=1, sqrt(2) are null. Dominated convergence and dm(√s y)=s dm(y) give the local contribution |c|²∫_(|y|<1)dm(y)=|c|².

Finally (1) and summability/tail decay of B_a² imply a uniform vanishing bound for the mass divided by s outside any radius tending to infinity, up to the global o(1) from (2). Exhaust the plane by root-free-boundary disks. The compact limits increase to the sum C_f and remain uniformly bounded by the estimates; their tails tend to zero. This proves both finiteness C_f<=16 C_*·256e^49 M and the exact limit (3), without assuming isolated simple stars have any mutual distance at infinity.

## 5. Differentiability and the exact original terminal laws

For 0<s<1 the real zeros of B_s have planar measure zero. Indeed Gaussian convolution of the bounded Wigner function (bound M/pi from displaced parity) is real analytic in the physical coordinates, even entire in their complexification by the complexified Gaussian and its local integrable majorant. Its signed integral M>0 forbids identically zero. The nonzero real analytic zero-set lemma gives the assertion. Thus differentiation of the negative part is valid at every s, dominated on a compact s-interval by ∑ n b^(n-1) q_n in L1 for a fixed b<1 greater than s. In particular
    L'(s)=-int_Es ∂_s B_s
          =int_Es q_1 - 2s int_Es q_2 + O(M s²).
The higher terms bound is ∑_(n>=3)n s^(n-1) M=O(Ms²). For almost every z with q_0(z)>0 we have z not in E_s eventually. Since ∫q_2 dm=M and q_0 vanishes only on isolated zeros, dominated convergence gives ∫_Es q_2→0. Divide by s and use (3): L'(s)/s→C_f. The same estimates give |L'(s)|<=C s M and L(s)→0. Integration from zero (or absolute continuity from the locally uniform L1 derivative bounds) yields L(s)/s²→C_f/2. Multiplying by Y(s)=2(1+s)L(s) yields both original terminal coefficient and derivative claimed in §1.

Check the normalization directly on |1>: its pure-loss output with η=(1+s)/2 has W=e^(-|r|²)[-s+(1+s)|r|²]/pi, so Y(s)=2∫_0^(s/(1+s)) e^-x[s-(1+s)x]dx=s²+o(s²), exactly C_f=1.

The coefficient is not universally bounded by M itself. For example F(z)=(z²-2/3)/sqrt(2+4/9) is normalized and has simple stars ±sqrt(2/3). Its C_f=(24/11)e^(-2/3)>1, since e^(2/3)<2 (e.g. series), giving C_f>12/11. This only refutes a putative uniform terminal bound Y(s)<=M s²+o_f(s²). It is not a violation of F19.

## 6. Consequence for all physical finite-H inputs, including actual maximizers

Let D(s)=A_(sqrt(s))(T-M), t=s/(1-s). The independently audited Fourier law gives D(s)/M=(1+t) E exp(-t X)-1, where the probability law of X=|k|² from |hat p|² obeys EX=1. We recall the derivative explicitly:
    (dD/dt)/(M t)
       = E[X(1-exp(-tX))/t] - E[(1-exp(-tX))/t] - E[X exp(-tX)].
As t↓0 the first term increases to EX² (possibly infinity), the latter two converge to 1 each. Thus D'(s)/s→||Δp||²-2M in the extended sense, since dt/ds=(1-s)^-2 and t/s→1. The audited D(s)/s² limit is half the same quantity. If p fails real Sobolev H², both normalized denominator limits are infinite, while the two original Y limits just proved are finite; their ratios tend to zero. If p∈H², F has no simple stars (the local |v| singularity would contradict it), so C_f=0. The audited curvature identity gives ||Δp||²-2M=∫ p² |(F'/F)'|² dm strictly positive for every noncoherent f. Again the two ratios tend to zero. Consequently for **all noncoherent finite-H physical pure states**,
    lim_(s->0) Y(s)/D(s)=0,   lim_(s->0) Y'(s)/D'(s)=0.
Here derivatives are with respect to s, the squared instrument parameter. For sufficiently small s the denominator derivative is positive by its positive or infinite normalized limit. This is complementary to the root's direct denominator simple-star logarithmic law; it does not depend on finiteness of the H² remainder or even exponential localization.

For a hypothetical actual S>1 maximizer the result applies automatically, but the terminal and contact inequalities alone do not control the middle interval: ST(s)-J(s)=(S-1)M+S D(s)-Y(s)>0 at the terminal and is zero at s=1, with no contradiction. The stronger derivative-ratio limit likewise only proves terminal positive generation, not its continuation to contact. No endpoint improvement or bound on the global maximum is claimed.