# Boundary-integrable critical tails: subexponential normalized flux selection

Private follow-up to ROOT_REPAIRED_REMOTE_WEIGHTED_PROBES_AND_SHARP_FLUX_RKHS.md. This works at a finite exponential-moment boundary that is itself integrable. It provides a useful partial upper control on the normalized nodal flux (after compensating the boundary tilt), **not** a finite unweighted total flux bound. It does not eliminate critical tangents or solve F19.

Use natural Bargmann coherent label z, moment domain K=int{b:∫a_F(z)e^(b·z)dμ_H<∞}. Let b∈∂K finite with u(z)=a_F(z)e^(b·z) integrable, 0<M=∫u<∞. Since b is finite boundary and 0 interior, b≠0 and u has no positive radial exponential moment. All geometric comparisons below use natural Wigner midpoint m (physical √2m up to the fixed conjugated momentum convention). Constants may depend on f,b; only boundedness is claimed.

## 1. Heavy-tail selection without a spurious local convolution-equivalent assumption

For t_n↓0 set w_n(y)=exp(t_n min(|y|,R_n)), with R_n chosen so Z_n=∫ u w_n=2M. Existence follows by continuity in R, from value M at zero to infinity by monotone convergence as R→∞ (no positive radial exponential moment). Define λ_n(dy)=u(y)w_n(y)dμ_H/Z_n. On every fixed compact, w_n→1, hence at least half the λ_n mass escapes all compacts. The elementary subadditivity of min(|·|,R_n) gives w_n(y+v)≤w_n(y)w_n(v). Its log-Lipschitz bound also gives w_n(y−v)≤e^{t_n|v|}w_n(y).

For a random y under λ_n and fixed v,
   E_{λ_n}[u(y+v)/u(y)] ≤ e^{t_n|v|}.
In particular, a weighted local-ratio envelope
   C_n(y)=∫e^{−|v|}u(y+v)/u(y) dμ_H(v)
has uniformly bounded expectation for sufficiently small t_n. Magnetized holomorphic submean for the entire e^(β z)F(z), β=b_x−ib_y, then gives
   u(y+v)/u(y) ≤ C C_n(y)e^{|v|}.
The absence of global maximum-normalized tangent points is not an obstacle: Markov selects y with uniformly bounded C_n simultaneously with other high-probability requirements. Also
   E_{λ_n}[(u*u)(y)/u(y)]≤Z_n
by submultiplicativity (convolution in dμ_H measure). This is an exact integrated ratio, not a claim of uniform local convolution equivalence of arbitrary heavy-tail densities.

## 2. Uniform weighted Laplacian and Kato-flux integrals

Because (1−ε)b is interior for some 0<ε<1, choose sufficiently small c>0 such that
   ∫ a_F(z) exp((1−ε)b·z+2c|z|) dμ_H(z)<∞.
This follows from the interior ball and finite directional net. Reduce c if necessary so c/ε<|b|. Outside the outward cone C={z:b·z>(c/ε)|z|}, u has the exponential slack ∫_{C^c}u(z)e^{c|z|}<∞. If both pair endpoints v,z are in C, the ratio
   D(z,v)=(1+|z−v|²)/(1+|z+v|²)
is bounded by a constant, since b·(z+v)≥(c/ε)(|z|+|v|). If one endpoint, say z, is outside C, the triangle inequality gives D(z,v)≤C'(1+|z|²). Thus
   ∫∫ u(z)u(v) w_n(z+v) D(z,v) dμ_H(z)dμ_H(v)≤C''
uniformly for t_n<c/2: for the two inside endpoints use Z_n², for one outside use submultiplicativity and the outside exponential-polynomial moment times Z_n. This argument retains the pair-separation derivative cost without assuming that the boundary-weighted distribution has a finite unweighted second moment.

Let (widetilde w(m)=W_f(sqrt2 m)) in natural midpoint coordinates. Coherent synthesis and explicit coherent cross-Wigner formula give absolute envelopes for |widetilde w| and |Δ_m widetilde w| by integrating a_F(z)a_F(v) times a fixed Gaussian centered at (z+v)/2, with a fixed polynomial degree two in pair separation and offset for the Laplacian. Gaussian integration and the preceding D estimate give
   ∫ e^{2b·m} w_n(2m)/(1+|2m|²) (|widetilde w(m)|+|Δ_m widetilde w(m)|) dm ≤C. (1)
For detail, put m=(z+v)/2+s. The exponential factor is e^{b·(z+v)}e^{2b·s}. The log-Lipschitz bound transfers w_n(2m) to w_n(z+v)e^{2t_n|s|}. The denominator is compared using 1+|z+v|²≤C(1+|2m|²)(1+|s|²). The remaining polynomial and exponential in s is integrated against the fixed Gaussian, uniformly. This accounts for both derivatives that land on the carrier and on its envelope.

Smooth w_n by convolution with a fixed compact nonnegative probability mollifier. Its ratio to the original positive w_n is bounded above and below by e^(±C t_n), and first and second derivatives of the smoothed weight are bounded by fixed constants times the weight (differentiate the mollifier and compare by log Lipschitz). Then use the distributional Kato measure
   Λ=(Δ_m |widetilde w|−sgn(widetilde w) Δ_m widetilde w)/2 .
At the actual optimizer regular crossing charts identify this with |∇_m widetilde w| ds; isolated definite contacts have no mass. For the smooth positive version of the weight in (1) its Laplacian is bounded by C times itself. Integration by parts with compact expanding cutoffs and (1) gives
   ∫ e^{2b·m} w_n(2m)/(1+|2m|²) dΛ(m)≤C.                      (2)
The final weight may be replaced by the unsmoothed one by the bounded ratio. There is no assumption of globally bounded negative-region geometry.

## 3. Selected tangents with a genuine compensated-flux growth bound

For a remote coherent center y define the recentered measure
   widehat η_y(dx)= [a_F(y)(1+|y|²)]^{-1} Λ(d(x+y/2)).
Apart from fixed coordinate factors (and the harmless 1 for large y), it dominates the longitudinally projected normalized flux of ROOT_REPAIRED_REMOTE_WEIGHTED_PROBES_AND_SHARP_FLUX_RKHS.md. For every fixed δ>0 we obtain the uniform expected bound
   E_{λ_n} ∫ exp(2b·x−δ|x|) dwidehat η_y(x) ≤C_δ
for sufficiently small t_n. Indeed the factor u(y)/a_F(y)=e^{b·y} in λ_n cancels the recentering tilt e^{−b·y} exactly. Exchange the two nonnegative integrals:
   (1/Z_n)∫ e^{2b·m} dΛ(m)
       ∫ w_n(y)/(1+|y|²) exp(−δ|m−y/2|) dμ_H(y).
Set y=2m+v inside. The inner integral is bounded by constant times w_n(2m)/(1+|2m|²) because log Lipschitz costs only e^{t_n|v|}, denominator comparison costs at most C(1+|v|²), and exp(−δ|v|/2) pays these uniformly for t_n≤δ/4. Equation (2) now applies.

Choose t_n tending sufficiently fast to zero, and for the countable sequence δ=1,1/2,1/3,... impose success thresholds for these random weighted masses with summable failure probabilities of total less than .1 (Markov with their fixed constants). Impose also a bound on C_n(y) from §1 with failure less than .1. Because λ_n has at least .4 mass outside disks whose radii tend to infinity, one can choose y_n remote satisfying the envelope requirement and the first n compensated-flux requirements. Normalize the magnetic translates of F at y_n as in the earlier tangent construction. Their coherent envelopes obey a common exponential radial bound, and Montel gives a nonzero local limit h, h(0)=1. The corresponding normalized nodal measures have a locally finite vague subsequence, since the positive weight for δ=1 is bounded below on each fixed compact. Fatou for compactly truncated positive weights shows every selected limit η satisfies
   ∫ exp(2b·x−δ|x|) dη(x)<∞ for every δ>0.                      (3)
Here η can denote the longitudinal projection in the preceding sharp matrix lemma after its fixed physical-to-natural rescaling.

The earlier remote Euler/tangent exclusion still implies such a limit h cannot itself be a finite-H physical state: choosing the admissible approximating h as the probe in the phase tangent dual would attain norm one, whereas the sharp remote real cross bound gives at most (2√2/π)/S<1. The local global-envelope selection concerns its normalized tail, not the creation of a new state from outside the domain.

**Precise remaining gap:** (3) is a compensated growth bound, not finite total unweighted mass. Critical-plane profiles with a nondecaying boundary-normalized envelope can have infinite unweighted (and even infinite tilted) local-profile mass while satisfying every δ estimate in (3). The infinite square-tangent reciprocal dual norm from the sharp RKHS inequality requires finite unweighted total flux to yield an immediate contradiction. Neither the pure convolution bound (1) nor the actual Hessian alone upgrades (3) to that conclusion. A new weighted-dual comparison that uses (3) directly, or another proof excluding such diffuse critical profiles, is needed. Thus this partial upper selection does not by itself eliminate an integrable boundary or close the global coefficient 1.