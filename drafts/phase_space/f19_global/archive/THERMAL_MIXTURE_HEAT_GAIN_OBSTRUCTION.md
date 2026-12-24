# How much can Gaussian heat smoothing and physical Husimi positivity alone buy?
Private F19 obstruction, 23 December 2026. This is NOT a counterexample to F19: the initial density below is not claimed to come from a pure self-Wigner square.

Fix U=11/5, a=13/20, λ=21/100, r=|s| in the standard physical plane. Put g(x)=exp(−x)+a exp(−λx), x=r²/(2L²). Choose p_*(s)=g(x)^4/(2π L² d), where d=∑_{k=0}^4 C(4,k)a^k/[4+(λ−1)k]. Put b=1/2+2a/(1+λ)+a²/(2λ), e=1/4+2aλ/(1+λ)²+a²/4. Straight radial integration gives L²=2U²d/b² and U=∫√p_*/(2√π). The terminal D=I U²/2=2be/d, where I=∫√p_*|∇log√p_*|² /∫√p_*.
 D=11617213464645517/12432756736060441 < 0.93441,
 L²=261087891457269261/59982154302711250.
The physical density is a convex mixture of normalized circular Gaussian distributions with coordinate variances v_k=L²/h_k, h_k=4+(λ−1)k, and respective mixture weights w_k=C(4,k)a^k/(h_k d). The smallest v_k is >1.088, exceeding the vacuum variance 1: p_* is exactly a valid physical Husimi function of a finite mixture of zero-centered thermal states.

At t*=1/4 Gaussian heat adds variance 1/2. Set p_0 to the normalized Gaussian mixture with the same weights and variances v_k−1/2. It is positive and heat evolves exactly to p_*. Writing x=r²/2, one has
 J0²=(∫√p_0/(2√π))²=1/2 [∫₀^∞ sqrt( Σ w_k/(v_k−1/2) exp(−x/(v_k−1/2)) ) dx]².
The integrand is log-convex (log-sum-exp of affine functions, divided by two); hence it is convex. Restrict to [0,125] and use the midpoint sum over 2000 panels of width 1/16 to obtain a rigorous lower bound. For each exp(−z), use (1−z/2³⁰)^(2³⁰) when base is nonnegative; its fixed-point lower bound is computed with 30 downward-rounded squarings at 100 binary bits. All other operations rational or downward rounded; square root by integer sqrt. Results:
 J0² >3.904047, U²−J0² <0.935953.
The executable verifier check_heat_positive_obstruction.js uses integer arithmetic only and asserts all input variances, D<0.93441 and U²−J0²<0.94. The tighter decimal upper bound is INTEGER-rounded upward in its output.

Sharp GN supplies κ_T>0.93110941705, so the integrated improvement can be under 0.004844 at U=2.2 even when thermal-mixture realizability and nonnegative heat precursor are imposed, and endpoint D−κ_T is under 0.003301. Any +0.02 improvement throughout this U range must use extra structure of equal pure input, not only these ingredients. These examples are consistent with the strict/non-effective compact-scale gap in HEAT_TANGENT_EVEN_SLICE_CURVATURE.md.