# Place the phase switch on both sides: a quadratic axis-error floor and a calibration witness

**Wenrui Ma · AI-assisted working note, 23 December 2026.** Theory and deterministic numerical checks, not a hardware experiment or a claim of novelty.

## The experimental decision

If the same imperfect phase switch can be inserted independently **before and after** a short dephasing wait, the unknown longitudinal signal has to leak through *twice*. With unrelated unknown preparation and measurement axes the worst-case systematic floor scales as $\min(1,\sin^2\theta/\alpha)$ rather than a linear tilt floor; $\alpha$ is a lower bound on the observed zero-wait signed contrast, not an assumed fidelity. Eight raw settings suffice. A matching indistinguishability construction below uses **all eight**. If the preparation and readout directions genuinely match and the two rotations are inverses, the systematic floor is instead $O(\sin^2\theta)$ regardless of $\alpha$. The statistical cost still depends on $\alpha$.

The preceding [single-switch calculation](PHASE_CYCLE.md) used only one insertion after the wait. A second switch location is a real resource. This note does not say that eight settings are minimal. Projects with room for a longer wait may prefer the [three-wait alternative](HORIZON_COST.md); these lower bounds do not apply to that menu.

## Protocol and identity

Work in the Bloch ball. Write $z$ for the unit physical dephasing axis, $D_d=dI+(1-d)zz^T$, and use waits $j=0,1$ with $d_0=1,d_1=q\in[0,1]$. The unknown input is $r$ and the binary readout $Y=\pm1$ has mean $\beta+m^T r$ when no channel is applied; $\|r\|\le1,\ |\beta|+\|m\|\le1$. Let $L,R$ be proper rotations for the pre- and post-wait switch; their angles and axes need not match. In each setting with pre-bit $e$ and post-bit $f$, the raw mean is
\[
b_{jef}=\beta+m^TR^fD_{d_j}L^e r.
\]
Putting a gate on both sides is not the same as always applying both: the four on/off combinations distinguish the desired signed contrast. In a polarization implementation the two slots correspond to switchable polarization retarders on opposite sides of the dephasing element (or a programmed pulse applied in the two time slots). The bypass and the inserted gate must differ only by the specified polarization operation; loss, readout changes, uncontrolled delays or a different dephasing channel in different arms require a new model. No retarder performance is assumed from its label.

Let $S_L=(I-L)/2$, $S_R=(I-R)/2$. The alternating sum of the four on/off settings divided by four is
\[
A_j=\tfrac14\sum_{e,f}(-1)^{e+f} b_{jef}
=m^T S_R D_{d_j} S_L r=d_j V+(1-d_j)C,
\quad
V=m^T S_R S_L r,\quad C=(m^T S_R z)(z^T S_L r).
\]
This is a signed data contrast, not a nonphysical gate secretly applied to a qubit. For a rotation $U$ through $\phi$ about an axis making angle $\theta$ with $z$ (the axis may be taken unoriented),
\[
p_U:=\tfrac12(1-z^TUz)=\|S_U z\|^2=\|S_U^T z\|^2
=\sin^2(\phi/2)\sin^2\theta .
\]
Consequently $|C|\le\sqrt{p_Rp_L}\le \sin\theta_R\sin\theta_L$. A perfectly aligned switch on either side cancels the floor even if the other is tilted, provided $V\ne0$. Weak switches may also reduce $p_U$ but can destroy $V$; leakage alone is not a quality measure. For equal tilt bounds $\theta$ and $|V|\ge\alpha$, the population ratio's error is at most $(1-q)\sin^2\theta/\alpha$. For example, at $\theta=2^\circ,\alpha=0.2$ the worst-case systematic bound is $0.0061(1-q)$, not a measured error; the one-sided bound at the *same measured contrast* would be $0.175(1-q)$.

## Shots, drift and time

On shot $i$ draw three independent fair bits $j_i,e_i,f_i$, independent of its nuisance parameters conditional on the past. The conditional state, measurement, offset, and the two rotations may vary predictably. There is still one fixed $q$. Assume $|\bar V|\ge\alpha>0$ on allowed histories, where bars denote averages over all $N$ realized shots, not separately selected subpopulations. Let $B$ bound $|\bar C|$. For instance $B=\sin^2\theta$ is valid for a uniform tilt bound, and Cauchy–Schwarz permits $B=\sqrt{\bar p_R\bar p_L}$ for time-dependent pulses. This does not establish those leakage values experimentally.

Estimate $A_j$ by $M_j=(2/N)\sum_i {\bf1}_{j_i=j}(-1)^{e_i+f_i}Y_i$. Each unnormalized summand is in $[-2,2]$ and has conditional expectation $d_j V_i+(1-d_j)C_i$. Conditional Hoeffding plus a union bound gives both errors $\le h=\sqrt{8\log(4/\delta)/N}$ against the corresponding realized predictable averages. If $h<\alpha$, the clipped ratio (arbitrary fallback for zero denominator) satisfies, with probability at least $1-\delta$,
\[
|\mathrm{clip}_{[0,1]}(M_1/M_0)-q|\le
\min\!\left(1,\frac{2h+(1-q)B}{\alpha-h}\right).
\]
For $0<\epsilon\le1$, $B\le\alpha\epsilon/2$ and $N\ge 288\log(4/\delta)/(\alpha^2\epsilon^2)$ suffice ($h\le\alpha\epsilon/6$). The required worst-case tilt with two identical bounds is therefore of order $\sqrt{\alpha\epsilon}$ rather than $\alpha\epsilon$ as a sufficient tolerance for the one-sided model. Each trial uses at most one wait of duration $t$ and two pulses; under uniform bits, its expected intentional wait is $t/2$ and its expected number of pulses is one. Actual wall time includes reset/readout, switching and calibration; the one-sided toggle uses only half a pulse on average. No hardware runtime or universal net speedup is inferred.

At zero tilt, $r=x\perp z,m=\alpha x,\beta=0$ and identical $z$ half-turns give raw means $(-1)^{e+f}\alpha d_j$. For $0<\epsilon\le1/12$ compare $q=1/2$ and $q'=1/2+3\epsilon$. In a time-$t$ arm the two binary probabilities differ by $3\alpha\epsilon/2$, with comparison variance at least $(1-(3/4)^2)/4=7/64$ (zero-time distributions are identical, including at $\alpha=1$). Thus per-shot KL is at most $21\alpha^2\epsilon^2$ by the Bernoulli $\chi^2$ upper bound. The KL chain rule applies to adaptive arm choices and the binary testing error sum is at least $\exp(-{\rm KL})/2$. Uniform success $1-\delta$ requires $N\ge\log(1/(4\delta))/(21\alpha^2\epsilon^2)$, $\delta<1/4$. This is a shot bound for this menu, not an impossibility result for arbitrary control.

## Why no processing of these eight arms can remove the bias

Choose one *known* half-turn about $k$, equally tilted on both sides; set $t_s=\sin^2\theta_\mathrm{actual}$, with $0<t_s\le\alpha/4$ and $0<\alpha\le1$. Take $v$ along the projection of $z$ into $k^\perp$, $w$ a unit vector in $k^\perp$ orthogonal to $v$. Thus $v\cdot z=\sqrt{t_s}, w\cdot z=0$. Put $a=\sqrt{(1+\alpha)/2}, b=\sqrt{(1-\alpha)/2}$ and use zero offset in both worlds:
\[
r_+=a v+b w,\quad m_+=a v-b w;\qquad
r_-=b v+a w,\quad m_-=-b v+a w .
\]
These are unit Bloch and projective measurement vectors with $m_\pm\cdot r_\pm=\alpha$. The actual longitudinal products are $c_\pm=t_s(\alpha\pm1)/2$. Set $q_\pm=(\alpha/2-c_\pm)/(\alpha-c_\pm)$, both in $[0,1]$. The half-turn negates *both* $r_\pm$ and $m_\pm$. Therefore all four raw zero-wait means are $(-1)^{e+f}\alpha$ and all four raw time-$t$ means are $(-1)^{e+f}\alpha/2$ in **both** worlds. Binary laws agree for every setting, hence also under arbitrary adaptive reuse of these settings. Yet
\[
q_- - q_+ = \frac{\alpha t_s}{2(\alpha-c_+)(\alpha-c_-)}
\ge \frac{4 t_s}{9\alpha}.
\]
Indeed $\alpha-c_+\le\alpha$ and $\alpha-c_-\le9\alpha/8$. At least one world has expected absolute estimation error at least half this separation. If $\theta$ is an **upper tolerance**, choose $t_s=\min(\sin^2\theta,\alpha/4)$ to get an order $\min(1,\sin^2\theta/\alpha)$ obstruction for the class. The cap is not a pointwise claim about every exact larger tilt. A perfect calibration of this common pulse's rotation or of its flip probability does not distinguish the two worlds: it is the unknown preparation/readout pair that differs.

**What changes under matched SPAM?** If $m_i=\lambda_i r_i$, $\lambda_i\ge0$, and $R_i=L_i^{-1}$ (automatically for the same half-turn), then $S_R=S_L^T$. Hence $V_i=\lambda_i\|S_Lr_i\|^2\ge0$, $C_i=\lambda_i(z^TS_Lr_i)^2$; $S_Lr_i$ lies in the pre-pulse axis's perpendicular plane, giving $0\le C_i\le V_i\sin^2\theta$. The population systematic error is at most $(1-q)\sin^2\theta$ even at small visible contrast; the sampling term still grows at low contrast. Merely using the same instrument does **not** certify $m_i\parallel r_i$ or $R_i=L_i^{-1}$. The order is tight: in the two worlds take $r=v$ versus $w$, $m=\alpha r$, and $q=(1/2-t_s)/(1-t_s)$ versus $1/2$ for $0<t_s<1/2$. All eight raw means again agree but the parameter difference is $t_s/[2(1-t_s)]$.

## Calibrate the relevant leakage, not a nominal axis

With an **independently trusted preparation** of the physical $+z$ eigenstate and a **trusted projective readout in that same physical basis**, inserting $U$ at zero wait gives an observed $-z$ probability exactly $p_U$. A nominal lab axis not independently tied to the dephasing eigenbasis does not suffice. In a stable pulse, $p_U$ is what the contrast bound needs, even when the angle is not known: a small result **does not by itself certify a small axis tilt**. The identity has zero flip for every choice of its nominal axis and gives no contrast. For a half-turn, $p_U=\sin^2\theta$. An independent lower bound $|\sin(\phi/2)|\ge s_0>0$ would give $\sin\theta\le\sqrt{p_U}/s_0$.

For a stationary common rotation and ideal references, zero flips in $K$ independent calibration trials gives the exact one-sided $1-\delta_c$ upper binomial endpoint $U=1-\delta_c^{1/K}\le\log(1/\delta_c)/K$. For different pre/post operations use separate bounds $U_L,U_R$ with total allocated error probability $\delta_c$; take $B=\sqrt{U_LU_R}$. For a common pulse take $B=U$. Thus an all-zero run of $K\ge 2\log(1/\delta_c)/(\alpha\epsilon)$ permits the sufficient calibration budget $B\le\alpha\epsilon/2$. This is a certificate conditional on the observations, not a promise that the device will pass. No-flip data from a separate stable run certify neither future drift nor a changing instrument. With a *known*, independent, symmetric readout bit-flip rate $\eta<1/2$, instead bound the observed probability $p_{\rm obs}=\eta+(1-2\eta)p_U$, then transform its confidence interval back to $p_U$. An unknown reference error confounded with leakage cannot simply be subtracted.

**If the trusted reference ports can be crossed with the actual experiment, remove the floor.** The above pulse-only calibration bounds $C$ but cannot determine its sign or value for unknown $r,m$. Under **stationary** $r,m,L,R$ one can do more with the same trusted resources. At zero wait (i) prepare trusted $+z$, use the actual readout, toggle only the post pulse; the half-difference gives $a=m^TS_R z$. (ii) Use the actual unknown preparation, use the trusted $z$ readout, toggle only the pre pulse; this half-difference gives $b=z^TS_Lr$. Readout offsets cancel within each contrast. These are two additional contrasts (four nominal settings, no long waits). Now $C=ab$, hence $q=(A_1-ab)/(A_0-ab)$ whenever $\kappa=|V-ab|>0$, irrespective of the tilt. A pure pulse calibration and these two crossed calibrations are **alternative** experimental choices; the latter need the reference ports to be interchangeable with the working ones without altering the other operations. They add new data not present in the lower-bound menu.

For confidence bookkeeping, if $|\widehat A_j-A_j|\le h$, both crossed contrasts are estimated within $g_a,g_b$ and clipped to $[-1,1]$, then $|\hat a\hat b-ab|\le g_a+g_b=:g$. The corrected clipped ratio has error at most $(2h+(1-q)g)/(\kappa-h-g)$ if the denominator bound is positive. For $K$ independently randomized toggle shots per stationary cross, use $K^{-1}\sum(-1)^eY$ and $g_a=g_b=\sqrt{2\log(4/\delta_c)/K}$ for simultaneous coverage $1-\delta_c$. In arbitrary correlated preparation/readout drift, products of separately estimated averages are **not** the average of shotwise products; this stationarity restriction cannot be dropped. Contrast $\kappa$ measures sensitivity to $q$: if it vanishes, correcting the floor does not create a signal.

## Relation to prior art and limits

[Bodenhausen, Kogler & Ernst (1984)](https://doi.org/10.1016/0022-2364(84)90142-2) systematically designed NMR phase cycles to select desired coherence-transfer pathways; [Mueller et al. (2019)](https://doi.org/10.1038/s41467-019-12602-x) used phase cycling in optical multidimensional spectroscopy. Selecting a signed component by cycling controlled pulses is established technique. The narrow comparison here is an exact two-wait error expression, a calibration witness, and explicit physical pairs indistinguishable on a specified finite menu. General [gate-set tomography](https://arxiv.org/abs/2009.07301) considers different, richer experiment menus and gauge issues; it does not license assuming an unknown calibration axis is trusted. The paired obstruction here uses **different $q$**, not merely a coordinate relabeling. No priority claim, experimental validation, optimality over all menus, or conclusion about general open systems.

Run the standalone companion without dependencies: **node check_sandwich.js**. It compares direct raw rotation predictions with the contrast identity and checks all eight raw means in each counterexample.