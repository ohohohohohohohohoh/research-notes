# Seven freely chosen phases still cannot match prompt erasure feedback in a fixed-time drift model

**Wenrui Ma. Working note, 23 December 2026.** Prepared with AI assistance in derivation, adversarial checking and drafting. Mathematical model and exact rational benchmark, not a hardware result or a claim of priority.

## Question and answer

Does the apparent gain from replanning survive comparison against *every* predetermined seven-phase schedule, rather than one arbitrary grid of phases? Yes, for the worst flagged whole-frame erasure, if feedback is prompt and the six-parameter affine-drift model is appropriate. If two more patterns have already been committed when the failure is detected, the ordering reverses: one explicit fixed schedule beats even the best three-template repair policy in that model.

All seven attempts occur at the same times $t=-3,\ldots,3$. The target is the two centre-time quadratures $(c,s)$ in $y=a+c\cos\theta+s\sin\theta+t(b+d\cos\theta+e\sin\theta)+\eta$. The four nuisance coefficients are unrestricted. When only three distinct phase templates are allowed this is equivalent to three independent lines in time; when more phases are used the six coefficients are shared and the extra phase responses are **not** independent. Errors have zero mean, are mutually uncorrelated and have known variances $\sigma^2/w_i$; for adaptive policies we require conditional covariance to remain the same given the loss flags (for instance, errors and erasure are independent). Positive $w_i$ are normalized precision weights. All tabulated values use equal weights $w_i=1$.

Risk is the **largest eigenvalue of the best linear unbiased covariance** for the two quadratures, divided by $\sigma^2$, maximized over the slot erased. Allowing no erasure as another outcome cannot harm a fixed design; the adaptive policy values already include it. This is not average phase error, a Bayesian risk or a statement about missing-at-random events averaged over their locations.

| Seven-slot design | Worst normalized variance |
|---|---:|
| Any deterministic nonadaptive choice of phases, even continuously variable | **at least $6/7=0.857142\ldots$** |
| One explicit nonadaptive, continuously selectable design below | $[0.984505869714,0.984505869715]$ |
| Best adaptive three-template policy; zero extra slots committed after loss | $[0.562271651176,0.562271651177]$ |
| Best adaptive three-template policy; one extra slot committed | $[0.564178285201,0.564178285202]$ |
| Best adaptive three-template policy; two extra slots committed | $[1.666666666666,1.666666666667]$ |

The true optimum fixed-phase risk is bracketed, not determined. The guaranteed relative variance reduction for immediate feedback against *any* eligible fixed schedule is at least 34.4%. The two-slot reversal refers specifically to a controller restricted to the three templates; a free-phase adaptive controller may always ignore feedback. Acquisition time and equal commanded per-attempt dose can be matched if all patterns cost the same and switching does not extend the burst. Under one erasure each equal-weight arm retains six equally weighted readings. Identical detector photon counts are **not** guaranteed: scene brightness and pattern affect them, and this is not a general shot-noise result.

## Lower bound, including rank-deficient possibilities

For any seven positive weights of total $U=\sum_i w_i$, the lower bound is $6/U$ in units of $\sigma^2$. This allows a deterministic competitor to reallocate precision among frames. A fixed total precision budget need not correspond to a fixed wall-clock time or photons on a real instrument.

Write $X$ for the whitened seven-by-six design, with rows $\sqrt{w_i}(1,\cos\theta_i,\sin\theta_i,t_i,t_i\cos\theta_i,t_i\sin\theta_i)$. Let $L$ select coordinates two and three in this ordering. A nonestimable target after any loss has infinite risk. Otherwise:

1. **The full matrix has rank six.** Deleting the centre leaves at least three distinct off-centre phases: if there are at most two, one can change $(a,c,s)$, including a nonzero quadrature change, while keeping all their sampled intensities fixed even with zero slope changes. Since both quadratures are estimable in the full experiment, any null parameter vector must be $(a,0,0,b,d,e)$. The centre row forces $a=0$. At each noncentral slot, $b+d\cos\theta_i+e\sin\theta_i=0$; a straight line cannot contain three distinct points on the unit circle, forcing all three coefficients to vanish.

2. **Only one residual degree of freedom is available.** Set $G=X^\top X$, $P=XG^{-1}X^\top$, $C=LG^{-1}L^\top$ and $B=LG^{-1}X^\top$. Then $BB^\top=C$. For column $b_i$ of $B$ and $d_i=1-P_{ii}$ one has $\sum_i d_i=1$. If $d_i>0$, deleting exposure $i$ gives target covariance $C_i=C+b_i b_i^\top/d_i$ by rank-one inversion. If $d_i=0$, deletion would lose rank. Then $G^{-1}x_i$ is a null parameter of the deleted design (where $x_i$ is the transposed row), and target estimability requires $b_i=0$. Such indices do not contribute to the sum below.

3. Write $R$ for the worst deleted-design risk. For any $\rho>R$, $C\preceq R I$ and, at every index, $b_i^\top(\rho I-C)^{-1}b_i\le d_i$. This follows from $b_i b_i^\top\preceq d_i(\rho I-C)$ for positive $d_i$, and is immediate for $b_i=0$ otherwise. Summing gives $\mathop{\rm tr}[(\rho I-C)^{-1} C]\le1$. Apply convexity of $x/(\rho-x)$ to the two eigenvalues of $C$: $2(\mathop{\rm tr}C/2)/(\rho-\mathop{\rm tr}C/2)\le1$. Let $\rho\downarrow R$ to obtain $R\ge(3/2)\mathop{\rm tr}C$.

4. Split $X$ into its two target columns $Z$ and four nuisance columns. The marginal information for the target is $C^{-1}=Z^\top(I-P_{\rm nuisance})Z$, where the projection removes the nuisance columns. Thus $\mathop{\rm tr} C^{-1}\le\mathop{\rm tr}Z^\top Z=\sum_i w_i=U$, because $\cos^2\theta_i+\sin^2\theta_i=1$. The arithmetic-harmonic mean inequality for the two eigenvalues yields $\mathop{\rm tr}C\ge4/U$. Together these prove the claim.

The lower bound is conditional on the realized fixed design, with arbitrary placement of a loss. It must not be read as a bound against a randomized fixed schedule scored only *after averaging* over a hidden seed and a loss independent of that seed.

## A constructive upper bound and practical consequence

Choose the following fixed angles via rational half-angle tangents in time order:
$$\tan(\theta_i/2)=(0,\ 7/8,\ 39/5,\ -8/7,\ 39/5,\ 7/8,\ 0).$$
The resulting cosines and sines are rational. The included [exact checker](fixed_free_check.py) explicitly constructs each of the seven deleted information matrices, inverts it over the rationals, and uses positive semidefiniteness of a two-by-two matrix to bound the larger target eigenvalue. The worst case is losing the centre. This yields the upper bound shown above; no optimality of these angles is claimed. The three adaptive results can be recomputed using [certify.py](certify.py) and [lag_check.py](lag_check.py).

For a single-pixel laboratory validation, measure **when** the dropout flag becomes available relative to the projector queue and **how often whole frames actually drop**. If latency is two committed frames and arbitrary phases are available, the fixed sequence above is the better starting point under this metric. A different conclusion is possible for saturation of different pixels in different frames, camera shot noise, time-varying phase calibration, biased or regularized estimates, multiple losses, switching delays or spatial priors. No such hardware measurement is reported here.

Experimental design under lost observations is longstanding: see [Herzberg and Andrews (1976)](https://doi.org/10.1111/j.2517-6161.1976.tb01596.x) and [Smucker et al. (2017)](https://doi.org/10.1016/j.csda.2016.12.001) for missing-run robustness and leverage-based criteria. In optics, [optimal phase shifting with arbitrary steps and phase noise](https://www.sciencedirect.com/science/article/abs/pii/S014381661830931X) studies a different error model. The comparison here specializes elementary regression identities to a stated erasure and latency game; it does not establish literature priority.

### How much unequal detector variance can the ordering tolerate?

The same comparison has a conservative calibration test. Suppose that, on every admissible schedule and flagged-erasure branch, the covariance matrix of the surviving additive intensity errors lies between $m\sigma^2 I$ and $M\sigma^2 I$ in positive-semidefinite order, with $0<m\le M$. For independent readings this simply bounds the ratio of the largest to the smallest per-frame error variance. For any linear unbiased estimate with coefficient matrix $A$, its covariance lies between $m\sigma^2AA^\top$ and $M\sigma^2AA^\top$. Optimizing over estimators and schedules preserves the corresponding worst-risk bounds: for the upper bound use the unit-noise estimator; the lower bound applies even if heteroscedasticity is known. Thus the immediate-feedback advantage survives if $M/m < 1.5244$; with one locked slot it survives if $M/m < 1.5192$. In the opposite ordering, at two locked slots the displayed fixed design still wins if $M/m < 1.6928$. These rounded-down thresholds are sufficient, not necessary; failing one does not prove the opposite ordering. This argument requires conditional zero mean and the stated covariance sandwich; it does not cure signal-dependent censoring, model misspecification or drift outside the linear family.
