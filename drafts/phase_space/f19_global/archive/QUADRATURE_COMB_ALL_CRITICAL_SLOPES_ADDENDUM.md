# The Gaussian boundary-layer multiplier bound needs no regularity of B

With the definitions in QUADRATURE_COMB_GROWING_WINDOW_MULTIPLIER.md, (4) follows from the actual all-g half-space inequality (1) for every maximizer and every direction with finite critical slope. No exponential-type assumption is used. For v>1 and Na<=eta v, the exponential tilt density p_v(u) is at least c v on 0<=u<=1/v (its denominator is <=1/v), and E_v exp(Na u)<=C_eta. Undo the Laurent dilation at each such u, at cost <=exp(eta), and integrate, rather than selecting a point or replacing B values. This yields the regularity-free necessary condition
[
 v\int_0^{1/v}\Big\|\sum_{|j|\le N}d_j B(v+u-ja)e^{ij\theta}\Big\|_{L^1(\mathbb T)}du
 \le C_\eta (\pi S H/2)\Big\|\sum_{|j|\le N}d_j e^{ij\theta}\Big\|_{L^1(\mathbb T)}.
]
The constants are independent of v,a,N,d (with Na<=eta v). This is an average of the norm, not just a multiplier test for averaged samples. The pointwise multiplier as stated in the main note follows with a bounded derivative on a half-line (or another proved appropriate modulus); it is not asserted without such input. This extends the necessary test to every finite-slope direction, whether the opposite/orthogonal quadrature is Gaussian-critical or broad. No conclusion about all-broad states is made.