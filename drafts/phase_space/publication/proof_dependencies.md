# Proof dependencies for the three results

本文件保留此前审计记录。2026 年 12 月 3 日终轮的无损混态锐系数、猫态损耗证明、条件制备推论、文献判读及待签事项见[最终修改报告](FINAL_REVISION_REPORT.md)和[作者确认清单](AUTHOR_CONFIRMATION.md)。


| Destination in the Letter | Necessary inputs | Independent lower bound or endpoint |
|---|---|---|
| I · all pure inputs at fixed mode number | FNT generalized Wehrl stability, centered Bargmann representation, polarized Wigner estimate, exact vacuum linear term, dimension-weighted Jensen potential, distributional Green comparison and finite-radius interior energy, then \(A\)-norm Fejér passage. | Pairwise separated coherent packets give the phase average. Multiple active mode directions show that entangled states can approach the coefficient. |
| II · fixed nonzero loss, input defect | Centering, tightness in coherent-amplitude norm, total-variation contraction and negative-point localization. The fixed-loss vanishing argument can use an order-\(D\) interference upper bound. | \(\eta=0\) gives vacuum identically. For \(\eta\le1/2\) the output is Wigner positive for any input. |
| II · input double scaling | Fixed-loss ingredients plus the sharp lossless upper coefficient from I; Jacobian and Gaussian attenuation evaluated at the negative-region radius, uniformly over the defect cap. | Even \(2k\) number state mixed **coherently** into the vacuum; take \(k/\log(1/\delta)\to1\) and ensure the normalized input is inside the cap. \(\lambda=\infty\) needs only the upper bound and positivity. |
| II · output fixed loss | FNT mixed-state overlap leakage (proof Eq. 36), beam-splitter kernel, Hilbert-space-valued purification, environment pointwise estimate and uniform output tails. | The zero-defect endpoint at \(\eta=0\) has empty positive-defect domain. The power bound for \(1/2<\eta<1\) need not be sharp. |
| III · subcritical cutoff | The same negative-point localization, the centered degree constraint, polynomial reversal and gamma-tail stochastic domination. | Strict proportional gap below one makes the tail tend to zero. This step does not decide the endpoint one. |
| III · positive example and full recovery | An even monomial, boundary-layer scaling, integrable majorants for \(1<c<2\), angular projection identity and Mellin/Beta integration. | Recovery uses the limit \(c'\uparrow2\) after the defect limit, and the unrestricted upper bound I. No all-state intermediate optimizer was used. |

The output-only theorem has no dependency on a conjectured output crossover. The subset results in the historical midpoint and one-photon files are not premises of I–III. Generalized Wehrl stability, original loss-channel identities and known cat interference have separate bibliographic attribution. [Result-level graph](dependency_graph.md) · [Source-to-theorem records](theorem_registry.md) · [References and prior art](novelty_matrix.md)
