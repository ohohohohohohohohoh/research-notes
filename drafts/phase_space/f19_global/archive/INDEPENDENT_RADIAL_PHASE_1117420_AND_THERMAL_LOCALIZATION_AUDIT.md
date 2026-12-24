# Independent reviews of new 04:12 F19 results

24 December 2026. No publication and no claim of S=1.

## Global upper: FULL PASS
ADAPTIVE_RADIAL_PHASE_SYMBOL_GLOBAL_BOUND_1117420.md SHA256 28CB8F7FDF5DA585974C6E2602DF625BD6EC91866745116256B5D2B0BAAA5204.
Verifier verify_radial_phase_shell_1117420.js SHA256 ED15A4AE2CE6B918E3D682FEF644306843C11057906C28B5F48630CEC0018172.
Independent Windows execution: PASS mesh=100, Hardy=4474, radial=576, rational vertices=17857; largest B upper 76999840040/10^12; K^2 upper 232989423048/10^12; small-x bracket 105438200000/10^12; S^2 upper 1248625999946/10^12. Independent thermal Astra also read full proof and reran verifier with same result.
Root review: exact Fourier Laurent coefficients q, 1-q^2, -q(1-q^2); all higher amplitude coefficients absent, variable rotation aligns two. Integrals a=(1+14e^-3)/3, b=2-9e^-3; vacuum leakage a/3. Half-open triangle/square mesh covers full normalized simplex, radial min at lower left, Hardy B convex and K^2 decreasing y. All outward enclosure signs correct including signed subtractions and positive exp-series intervals. x<=1/5 radial and Hardy bridges and x>=1/5 concave parity chord all pass. Existing fully audited physical splitter identities and heat k lower then complete-square and mixed-state transfer. New unconditional 1<=S<1.117420.

## All-rank thermal Gaussian localization and simple-star logarithmic deficit: FULL PASS (restricted scale)
ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md SHA256 5FEAF64A0F71D36765CEB59FEE593B5E4DE44972C081C15596D632EC353662DF.
Checked exact change of variables and two-copy Young bound; D=2^-N operator, Cauchy e/m<=norm(2^-N eta), phase-free 3-Lipschitz ratio; high sectors n>=4 dominated O(t^2) by fixed smoothed relative norm and o(t^2) pointwise v>0. Correct a2=exp(-|z|^2)(FF''-F'^2)/sqrt2, rel center area factor 2. Local magnetic Blaschke q<1 for all roots in radius2, disk4; positive harmonic log controls derivatives; on pole tail distance <=sqrt(3N/L) retain one factor supplies distance squared, q^{2N-2} N^3 bounded; multiple roots retain two factors and strong L^2. Local weighted simple star mass times L^2 tends .5 psi_j e^-|zeta|^2|F'|^2, dominated by summed local K_j^2. Tail of nu=2p dmu, y=|ell|/sqrt2 gives coefficient S*/2; truncated moment S* log(1/t), remainder tails O(Mt^2), strict deficit. If no simple stars strong L^2 gives quadratic coefficient; ell=0 iff coherent. Valid for fixed f, not uniform all f as t->0, and not t=1.

## Thermal generator and affine monotonicity: PASS in stated scope
THERMAL_LOCALIZATION_GENERATOR_AND_AFFINE_ONE_STAR_MONOTONICITY.md SHA256 35371010CC4FE94786E945353582B544B16BAA24DFF7AEAE2980FF2A62F4D62F.
Integrated localization scalars, homogeneity, cascade E_at, derivative at 1 and averaged E'_a verified; finite polynomial window relative degree no growth under displacement, integrability by previous smoothed relative H bound. Moving majorant and bilinear continuity in Hilbert norm correctly extend E1 to all Hilbert inputs. All-state generator sign is sufficient but unproved. Affine derivative and shift to u=tx give single-cross k(x); bracket exp((1-t)x) I0(2|c|sqrt(tx)) monotone, multiplier argument valid. Re-ran exact rational 256-bin script: PASS upper sum -1.5244741949184681 before positive common bin factor; sign upper bounding with k' having one interior minimum, negative tail, and exp alternating rational brackets correct. Squeezed Gaussian formula monotone. Not all one-star squeezed or many-star inputs; no thermal endpoint.

Scope of global bound unaffected by partial thermal results. All local files preserved.
