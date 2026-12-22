# Two waits suffice with an aligned phase cycle; a tilted half-turn can leave a linear ambiguity

**Wenrui Ma · AI-assisted working note, 23 December 2026.** Derivation, independent check, literature review and drafting involved AI assistance.

**Scope.** A working lemma and counterexample for one qubit, not a solution of the general open-system identification problem. The goal is to estimate the dephasing *channel at a fixed time*, not recover the whole noise spectrum or all preparation and measurement errors. This is a resource trade: an additional switchable operation in place of a longer wait. No experimental data or claim of novelty.

## What the extra operation buys

Write **z** for the physical dephasing axis. At wait $0$ the Bloch transformation is the identity; at wait $t$ it is
\[
D_q r=q\,r_\perp+r_z z,\qquad q=e^{-\gamma t},\qquad 0\leq q\leq 1.
\]
The unhalved diamond error for two channels in this *same known-axis family* is $|q-q'|$. Indeed the channels are Pauli mixtures with weights $(1+q)/2,(1-q)/2$, and the identity and Z-conjugation are perfectly distinguishable on an equatorial state.

Prepare an unknown Bloch vector $r$; a binary readout $Y=\pm1$ has expectation $\beta+m\cdot r$, with $\|r\|\le1$ and $|\beta|+\|m\|\le1$. Neither $m$ nor $r$ needs to point in the equatorial plane. The two bare waits then measure a signal $b+a q^j$ for $j=0,1$: an unknown floor $b$ cannot in general be separated from a transverse amplitude $a$ and the decay $q$.

Our extra switch, inserted **after the wait and before readout**, is either off or an operation $C$. For a given wait, take the expectation off minus that on, divided by two. The critical property is not a perfectly calibrated rotation angle. It is that **the switch leaves the two dephasing eigenstates individually unchanged**. In Bloch form $C(s)=Ts+d$, this is $d=0,\ Tz=z$. Equivalently $C(I)=I,\ C(Z)=Z$. Then the half-difference is
\[
H_j=\tfrac12 m\cdot(I-T)D_{q^j}r=q^j v,\qquad v=\tfrac12 m\cdot(I-T)r_\perp,
\]
where the zero-wait attenuation is defined to be one. Thus $H_1/H_0=q$ if $H_0\ne0$. Unknown readout bias cancels. An unknown angle about the right axis qualifies, even when it rotates both quadratures into one another. A perfect π turn is useful, not mandatory.

Within this **two-arm linear subtraction with no other calibration**, fixing the diagonal subspace pointwise is also necessary for rejection of the time-independent part for *every* preparation and readout: setting $r=0$ forces $d=0$, then varying $r_z$ and $m$ forces $Tz=z$. A specific SPAM pair can cancel leakage by accident. This is not a lower bound for all other possible control menus. Commuting with dephasing is not enough: a π turn about X commutes with $D_q$ but swaps the two Z poles.

## Shots and drift

On each shot draw independently two fair bits: wait $j_i=0,1$ and pulse $p_i=0,1$. Permit $r_i,m_i,\beta_i,C_i$ to vary with all *previous* settings and outcomes, but not with these fresh bits (except for intentionally applying the specified pulse and wait). Let $v_i$ be the aligned half-difference at zero wait and assume $|\bar v|=|N^{-1}\sum_i v_i|\ge\alpha>0$ on every allowed history. This is a signed contrast assumption; a pulse that becomes the identity or oppositely signed shots that cancel do not supply it.

Estimate $H_j$ by $M_j=(2/N)\sum_i {\bf1}_{j_i=j}(-1)^{p_i}Y_i$. Each summand before division by $N$ lies in $[-2,2]$ and has conditional mean $v_i q^j$. Conditional Hoeffding and a union bound give simultaneous errors at most $h=\sqrt{8\log(4/\delta)/N}$ about $\bar v q^j$ with probability at least $1-\delta$. These are martingale bounds against realized averages, not unbiasedness conditional on the entire realized history. For $h<\alpha$ the projected ratio $\hat q=\mathrm{clip}_{[0,1]}(M_1/M_0)$ differs from $q$ by at most $2h/(\alpha-h)$ on that event (return any value if $M_0=0$). In particular
\[
N\ge128\log(4/\delta)/(\alpha^2\epsilon^2),\quad 0<\epsilon\le1,
\]
suffices for additive channel error $\epsilon$. This uses four raw settings and waits no longer than $t$. Shot counts do not include pulse calibration overhead or guarantee a rate estimate near $q=0$.

A matching order lower bound holds **for this menu**, not unrestricted experiment design. Use a stationary physical subfamily $r=X,m=\alpha X,\beta=0$ and a Z half-turn; the raw means are $\pm\alpha q^j$. For $0<\alpha\le1/2$, $0<\epsilon\le1/12$, the hypotheses $q_0=1/2$ and $q_1=1/2+3\epsilon$ have per-shot Bernoulli KL at most $12\alpha^2\epsilon^2$ for any setting (zero for both zero-wait settings). The KL chain rule allows adaptive choices; the binary testing bound yields $N\ge\log(1/(4\delta))/(12\alpha^2\epsilon^2)$ for uniform success $1-\delta$, $\delta<1/4$. A *known* aligned π turn has the stronger symmetry $\mu_{j,\pm}=b\pm a q^j$; one can omit one of the four arms and calibrate $b,a$ at $j=0$. No four-arm minimality claim is made for imperfect pulses.

## Axis error is different from angle error

For an actual unital rotation $R_k(\phi)$, put $\ell=r_z\,m\cdot(I-R_k(\phi))z/2$. Then $H_0=v+\ell$, $H_1=qv+\ell$. For common predictable response across settings and averaged quantities,
\[
\left|\bar H_1/\bar H_0-q\right|=(1-q)|\bar\ell|/|\bar H_0|.
\]
If $|\bar H_0|\ge\alpha$ and the tilt of $k$ from $z$ is at most $\theta\le\pi/2$, then $|\ell_i|\le |r_{i,z}|\|m_i\|\,|\sin(\phi_i/2)|\sin\theta\le\sin\theta$. A useful sufficient calibration tolerance is therefore $(1-q)\sin\theta/\alpha$ smaller than the desired systematic error budget. Finite-sample errors add: when $|\bar\ell|\le\eta$ and $h<\alpha$, the same projected ratio obeys $|\hat q-q|\le[2h+(1-q)\eta]/(\alpha-h)$. Bounds on known longitudinal SPAM can sharpen $\eta$. An imperfect *angle* on an exactly aligned axis introduces no leakage term, only possible loss of contrast.

**Exact obstruction, including if the tilted pulse itself is known.** Fix $\theta>0$ small and a single actual π rotation about $k=(\sin\theta,0,\cos\theta)$. Use the same unit readout vector $m=(\cos\theta,0,-\sin\theta)$ and zero readout bias in both worlds. Because $m\perp k$, pulsing simply negates every raw mean. Fix $c=3/5$, $h_*=3/10$ and take either of two physical preparations
\[
r_\pm=c m\ \pm\sqrt{1-c^2}\,k,\quad
b_\pm=m_z(r_\pm)_z=c\sin^2\theta\mp\sqrt{1-c^2}\sin\theta\cos\theta,\quad
q_\pm=(h_*-b_\pm)/(c-b_\pm).
\]
Both states have unit norm, and for small enough $\theta$ both $q$ values are in $(0,1)$. The four raw means (zero wait off/on; nonzero wait off/on) are **exactly** $(c,-c,h_*,-h_*)$ in both worlds. Since outcomes are binary, all joint laws agree even under adaptive selection from these four arms. Allowing a known sign reversal $r\mapsto-r$ adds no distinction. Nevertheless,
\[
|q_+-q_-|=\frac{(c-h_*)|b_+-b_-|}{(c-b_+)(c-b_-)}
=\frac43\theta+O(\theta^3).
\]
At just $0.01$ rad the indistinguishable values are $0.49319234$ and $0.50652982$ (diameter $0.01333748$). No number of shots at these four settings guarantees precision below half this gap for both worlds at confidence greater than 1/2. Healthy zero-wait contrast $c$ does not certify alignment. Independent unknown preparation and readout directions are allowed; the construction is not a sharp bound for a constrained common-axis SPAM model.

## What the experiment does not certify

- The algebra identifies an extra physical capability, not a way to infer the alignment promise from the same four numbers. An external axis/offset calibration, different preparations/readouts, or additional informative waits may rule out the example. A frame-label update alone is not a pulse unless it actually changes the *relative* preparation/readout experiment in the required way.
- The invariant statement is about the dephasing fixed subspace: the control difference annihilates it. Gauge choices cannot turn an unknown lab relationship into a certificate. The counterexample has **different channel spectra** and agrees only on the restricted menu, so it is not just a coordinate change. Knowing $q$ does not specify a diamond-close laboratory channel if its physical dephasing axis is also unknown.
- Pulse-dependent changes to the readout itself, extra unbalanced idle time, duration-dependent SPAM, longitudinal relaxation or coherent precession require their own model and checks. Two points cannot by themselves certify exponential dynamics. Results concern a single unital dephasing family, binary fresh-copy experiments, and no ancilla.
- This is an analytical and synthetic diagnostic, not a laboratory result. [The companion check](check_phase_cycle.js) verifies the aligned identity for 2,000 deterministic synthetic instances and the four raw means for each tilted pair.

## Relation to prior work

Selecting components by cycling phases is established: [Bodenhausen, Kogler & Ernst (1984)](https://www.sciencedirect.com/science/article/pii/0022236484901422) develop phase cycles selecting coherence-transfer pathways in NMR. The directly relevant benchmarking precedent is [Harper et al. (2019)](https://doi.org/10.1103/PhysRevA.99.052350): a modified randomized benchmarking experiment eliminates a nuisance parameter before inferring decay. [Helsen, Battistel & Terhal (2019)](https://www.nature.com/articles/s41534-019-0189-0) extract noisy-gate eigenvalues robustly to SPAM using spectral tomography. [Nielsen et al. (2021)](https://quantum-journal.org/papers/q-2021-10-05-557/) explain gauge freedom and self-consistency in gate-set tomography. In contrast to [Álvarez & Suter (2011)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.107.230501), our pulse is **after** the sensing interval; it selects a readout contrast and does not reconstruct a bath spectrum. Four interleaved Ramsey experiments likewise predate this note; for a frequency-tracking application with two waits and two phases see [McCormick et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6986265/). No priority claim is made for the protocol. The point of this note is the explicit axis-versus-angle distinction, four-setting counterexample and finite-sample trade-off under the listed promises.

### Independent check under a stricter common-axis preparation and readout

Even when preparation and unbiased projective readout use the same unknown direction within each world, known tilt can still destroy identifiability. Use the same tilted half-turn about k=(sin θ,0,cos θ), with 0<θ<π/4. In world A set preparation/readout axis n_A=(0,1,0), q_A=1/2. In world B set n_B=(cos θ,0,−sin θ), q_B=(1/2−sin²θ)/cos²θ. Both n_A and n_B are perpendicular to k, so the pulse reverses the readout at every wait. The four means at waits 0,t in both worlds are exactly (1,−1,1/2,−1/2). The channel gap is (1/2)tan²θ, quadratic for small θ. Both instruments may be weakened by the same factor 1/2 to avoid saturated readout; the indistinguishability persists. This demonstrates a nonzero ambiguity even without additive bias or independent preparation/readout mismatch. It does not establish a linear lower bound in the stricter common-axis model or apply if the direction itself is separately calibrated.
