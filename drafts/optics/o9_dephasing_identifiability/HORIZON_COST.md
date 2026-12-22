# How long must a dephasing experiment wait? A horizon–cost tradeoff

**Wenrui Ma · AI-assisted working note, 23 December 2026.** The mathematical derivation, independent audit, code check and drafting were AI-assisted. This is a restricted statistical result, not a solution of general Lindbladian learning or a claim of priority. No hardware data. The [bounded-wait note](https://github.com/ohohohohohohohohoh/research-notes/blob/main/drafts/optics/o9_dephasing_identifiability/NOTE.md) treated three durations and a maximum duration of twice the target time. Here the cap can scale with the desired accuracy, and long waits are not free.

## Experiment and conclusion

Fix a target time t₀>0 and a time-independent qubit dephasing survival q=exp(−γt₀), with q in [0,1] (including the q=0 closure and interpreting q⁰=1). A single binary shot Y at a wait u t₀, 0≤u≤H, has conditional mean bᵢ+aᵢ qᵘ given the past and the fresh choice of u. The nuisance coefficients may change predictably with the full past, but are common to every current candidate wait; they produce valid binary means. For the specified, predeclared N-shot design the realized-history average of aᵢ is at least a known α>0 almost surely. A per-shot lower bound suffices but is not necessary. The single parameter q must hold at *every used duration*, not just one target interval and its first repeat. No coherent composition across shots, extra axes, ancillas, parallel probes, or duration-dependent SPAM. We estimate q to absolute error ε, equivalently error ε in unhalved diamond norm between these dephasing channels at t₀. This is not relative decay-rate estimation.

Charge c+v u per sequential shot, c,v≥0, c+v>0: c is reset/readout time and v=t₀ for physical time, while c=1,v=0 counts shots. For 0<α≤1/4, 0<ε≤1/12, 0<δ≤1/4, H≥2, the minimax budget for accuracy ε and confidence 1−δ is, up to universal constants,

    α⁻² log(1/δ) max{ (c+v) ε⁻², (c+vH)/(H⁴ ε⁴) }.

The protocol attaining this has a deterministic budget cap; the lower bound even allows fully adaptive, stopped protocols with a worst-case *expected* budget. The infinite-horizon limit is understood by dropping the second term. This is a worst-case-over-q statement, not a claim that slow decay alone requires the interior ε⁻² term. For H fixed the quartic penalty persists. With comparable fixed nonzero c,v, H of order ε⁻²ᐟ³ suffices to recover quadratic **physical time**; for shots alone the threshold is order ε⁻¹ᐟ². One need not always wait a full time of order ε⁻¹. When the ratio c/v can itself scale with ε, use the formula rather than a single crossover exponent. If 1−q≥κ for a fixed known κ>0, already H=2 gives a regular O(α⁻²κ⁻²ε⁻² log(1/δ)) shot guarantee using the separation of the first difference from zero. Excluding the endpoint q=1 while allowing q arbitrarily close to it does not improve the uniform lower bound.

## Upper bound: a multiscale nonadaptive experiment

Put K=floor(log₂ min{H/2,1/ε}), mₖ=2ᵏ (0≤k≤K). Use labels (k,j) with j=0,1,2 and wait j mₖ. Give each normalized response a tolerance τₖ=α mₖ ε/2048 for k<K, and τ_K=α(m_K ε)²/2048 at the last scale. Allocate δₖ=δ/2^(k+2) for k<K and δ_K=δ/4. Define nₖ=ceil(4 τₖ⁻² log(6/δₖ)), N=3Σ nₖ. On every shot draw one fresh label (k,j) with probability pₖⱼ=nₖ/N, independently across shots. Distinct labels with identical physical waits are allowed. Interleaving *all* scales, not just the three waits within a block, prevents between-scale predictable drift from allocating favorable contrast only to some scales.

For label ℓ let Mℓ=N⁻¹Σ 1{ℓᵢ=ℓ}Yᵢ/pℓ. Its deviation is a normalized martingale sum relative to the common realized-history mean μℓ=B+A q^(j mₖ), where B=mean(bᵢ), A=mean(aᵢ)≥α. This statement does not condition on the entire completed trace. Centered increments have conditional variance ≤1/pℓ and absolute value ≤2/pℓ. The bounded martingale Bernstein inequality gives P(|Mℓ−μℓ|>τₖ)≤2 exp(−nₖτₖ²/4) for τₖ≤1. Thus all tolerances hold except with probability ≤3δ/4.

Fit any q′∈[0,1] for which there exist A′≥α and B′ satisfying all |Mℓ−B′−A′(q′)^(j mₖ)|≤τₖ; return any default if this set is empty. Equivalently take the midpoint between the infimum and supremum of feasible q. The true q is feasible on the good event. At a fixed scale let r=qᵐ, r′=(q′)ᵐ, D=A(1−r), D′=A′(1−r′). The modeled responses of two feasible signals differ by ≤2τ at every label. Taking first differences yields |D−D′|≤4τ and |Dr−D′r′|≤4τ. Hence max(D,D′)|r−r′|≤8τ. Two useful bounds follow:

    |r−r′| ≤ sqrt(8τ/α);    |r−r′| ≤ 8τ/[α(1−r)]  when r<1.

The first uses max(1−r,1−r′)≥|r−r′|. If q≤1/2, use scale m=1 and the second bound, giving error ≤16τ₀/α≤ε. Otherwise take the first m where qᵐ≤1/2, if it exists. At that scale 1/4<r≤1/2 by doubling, |r−r′|≤16τ/α≤mε/128, and r′≥1/4−1/128. The inverse y↦y^(1/m) has Lipschitz constant ≤5/m on the interval between r and r′. If no such scale occurs, r=q^(m_K)>1/2. The first, uniform bound using τ_K guarantees |r−r′|≤m_K ε/16≤1/16, so the inverse has Lipschitz constant ≤3/m_K here. In every case |q−q′|≤ε. This also shows that taking the midpoint of the feasible range is safe. No division by a nearly zero observed first difference is necessary.

Expected waiting units are E U=3Σ nₖ mₖ, and the deterministic shot count is N=3Σ nₖ. For k<K, nₖ = O(α⁻²ε⁻²4⁻ᵏ[log(1/δ)+k+1]). The weighted sums Σ(k+1)4⁻ᵏ and Σ(k+1)2⁻ᵏ are finite, so there is no log H or log log penalty. The last scale costs O(α⁻² log(1/δ)(c+v m_K)/(m_K⁴ ε⁴)). Since m_K is within a factor of two of min{H/2,1/ε}, this yields the claimed expression. The ceilings are harmless since each target nₖ is ≥1 before rounding.

For a deterministic wall-time cap, each independent wait is in [0,2m_K]. A multiplicative Chernoff bound gives P(U>2 E U)≤exp(−E U/(6m_K)). Since E U≥3 n₀, m_K≤1/ε and n₀≥4(2048/(αε))² log(6/δ), this is ≤δ/4. Pre-generate the IID labels privately and return a default without taking any shots if their total would breach the cap; equivalently abort before crossing it. Coupling to the untruncated IID experiment shows total failure ≤δ without conditioning the concentration argument on a truncated design. For v=0 no time cap adjustment is needed. In the average-contrast formulation the promise is on every realized history of the predeclared, untruncated N-shot experiment; a per-shot sufficient promise avoids any extension subtlety. This analysis charges no classical postprocessing, waiting-time programming, or parallel resource discount.

## Lower bound: two separate two-point tests

For binary means μ,μ′, KL(Pμ||Pμ′)≤(μ−μ′)²/(1−μ′²). A separation >2ε reduces uniform ε-estimation to testing; transcript KL≥(1−2δ)log((1−δ)/δ). The sequential chain rule charges conditional KL only for executed shots, so the bounds apply to adaptive waits and to expected total cost at the null. For unbounded stopping use finite truncations and the usual sequential KL inequality for almost surely terminating protocols.

*Interior.* Take b=0,a=α and q₀=1/2, q₁=1/2+3ε≤3/4. Uniformly in this interval |∂q qᵘ|≤2u for 0≤u≤1 and ≤3 for u≥1 (bound u(3/4)^u/(3/4)). Hence one-shot KL≤Cα²ε² min(1,u), including u=0 and arbitrarily large u. Because min(1,u)≤(c+v u)/(c+v), every reliable protocol must spend Ω((c+v)log(1/δ)/(α²ε²)). Both instruments are physical, stationary transverse submodels.

*Weak-decay edge.* Put x=4ε and use (b,a,q)=(0,2α,1−x) versus (α,α,(1−x)²). The separation x(1−x)>2ε and both absolute binary means are ≤1/2. These are physically realizable tilted instruments with sharpness 2α and squared longitudinal components 0 and 1/2, respectively. At any u≥0 the absolute difference is exactly α[1−(1−x)^u]²≤α[u x/(1−x)]². Thus KL≤Cα² ε⁴u⁴. On [0,H], u⁴/(c+v u) is increasing (assign the zero-wait limit when c=0). The cost lower bound is Ω((c+vH)log(1/δ)/(α²ε⁴H⁴)). Together the two pairs give the stated maximum. A zero-cost, zero-information wait at u=0 is immaterial.

## Prior art and limitations

A direct statistical predecessor is [Maximin efficient design of experiment for exponential regression models](https://www.sciencedirect.com/science/article/pii/S0378375805001813): exactly an offset plus a decaying exponential is studied under independent errors and robust design criteria. See also [Han and Chaloner, 2003](https://doi.org/10.1016/S0378-3758(02)00175-1) for local optimal designs; [Helsen et al.](https://doi.org/10.1038/s41534-019-0189-0) for damped-mode inference in quantum channels. Geometric time ladders, exponential fits and randomized scheduling are not new. No exhaustive priority search for the precise finite-error, uniform boundary, elapsed-time criterion has been completed. Do not interpret these asymptotic exponents as practical acquisition recommendations: the displayed confidence constants are conservative, the predictable-current-setting exclusion is substantive, and additional random systematic readout or timing-dependent gain can invalidate the model. These guarantees do not convert an instrument with bounded coherence time into one that supports arbitrarily long exponential extrapolation.

**Reproducible algebraic check, not evidence from a device.** Enumerate ε=1/8,1/16,1/32,1/64 (the upper-bound algebra also works at 1/8), H=2,4,8,16,32,64,128, candidate q=i/128, q′=j/128 for 0≤i<j≤128 with q′−q>ε. At every such pair compute maxₖ (1−q^m)((q′)^m−q^m)/(8 τₖ/α). Of 205,373 pairs, none had maximum ≤1 (minimum maximum ≈93.855535). This verifies only the necessary feasibility-separation inequality on a finite grid; the proof covers continuous q.

**Additional priority checks.** [Gadat, Kahn, Marteau and Maugis-Rabusseau, §4.2, Theorem 4.2](https://perso.math.univ-toulouse.fr/gadat/files/2012/04/GadKahnMarMau18.pdf) obtain weighted minimax lower bounds for weak two-component contamination. Their location and weight can trade off at small separation: the corresponding fourth-order information signature is a known singular-mixture phenomenon, not a new generic exponent. It is a different experiment, not a proof for adaptively selected binary waiting times. [Dette, Martinez Lopez, Ortiz Rodriguez and Pepelyshev](https://www.sciencedirect.com/science/article/pii/S0378375805001813) directly study maximin-efficient designs for the bounded-domain offset-exponential mean. [Harper, Hincks, Ferrie, Flammia and Wallman](https://arxiv.org/abs/1901.00535) already use increased sequence lengths and nuisance removal to obtain multiplicative precision for randomized benchmarking. Neither a claim to have invented long interrogation nor a claim that this particular resource tradeoff is absent from the literature is warranted.


Reproduce the finite separation check with Python 3 (standard library):

```python
import math
n = bad = 0
smallest = math.inf
for eps in (1/8, 1/16, 1/32, 1/64):
    for H in (2, 4, 8, 16, 32, 64, 128):
        K = math.floor(math.log2(min(H/2, 1/eps)))
        for i in range(129):
            for j in range(i+1,129):
                q, z = i/128, j/128
                if z-q <= eps:
                    continue
                ratio = max((1-q**(2**k))*(z**(2**k)-q**(2**k))/(8*((2**k*eps) if k<K else (2**k*eps)**2)/2048) for k in range(K+1))
                n += 1
                smallest = min(smallest, ratio)
                bad += ratio <= 1
assert n == 205373 and bad == 0
print(n, bad, smallest)
```
