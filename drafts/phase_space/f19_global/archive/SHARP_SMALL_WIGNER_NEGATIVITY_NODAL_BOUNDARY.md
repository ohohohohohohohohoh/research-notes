# Sharp nodal derivative constant at the entire nearly nonnegative Wigner boundary

Private conditional-chain working result, 23 December 2026. This is not the full sharp F19 theorem. The extra condition here is on physically integrated negative volume J/M-1, not on Husimi deficit T/M-1; squeezed vacua may have arbitrarily large T/M while J/M=1.

**Claim.** Over the single-mode pure states of finite second absolute Husimi moment, D>0,
    lim_{epsilon down to 0} sup { N(f)/D(f) : J(f)/M(f) <= 1+epsilon } = kappa=2sqrt(2)/pi.
Consequently there exists a universal delta>0 such that N>=D>0 forces J/M >=1+delta. No numerical value for delta is proved.

We use T=H², M=||f||², J=int |W|, D/T=n=Var_nu(z)-2 and N=-(1/4) int sign(W) Delta W in the established lab/physical charts. Homogeneity, displacements and rotations are as in NODAL_MAXIMIZER_COMPACT_CORE_AND_METAPLECTIC_TEST.md. Normalize H=1 and center nu.

**Upper, divergent variance.** For every fixed q<1, EXACT_GAUSSIAN_MARKER_NODAL_THRESHOLD.md proves N <= m(q)^2 kappa n+B(q), B(q) finite and independent of the state, m(q)=2/(1+q). When n tends to infinity divide by D=n and send q up to one after taking limsup. No small-negativity hypothesis is required in this branch.

**Upper, bounded variance.** Fix a sequence with J/M tending to 1 and n bounded. The bounded centered second absolute moment is tightness for the H norm. The normalized Hilbert norms are bounded; taking a local Montel subsequence of the Bargmann symbols and using tightness yields strong H convergence to f with H=1 and finite absolute second moment. M and J converge by Hilbert continuity and the bilinear M1-Wigner bound. The nonzero limit has J=M, so W_f>=0 almost everywhere; Hudson's pure-state characterization makes f Gaussian. If f is coherent, T/M tends to 1 and SHARP_NODAL_DERIVATIVE_COHERENT_BOUNDARY.md gives limsup N/D<=2/pi. If f is a genuinely squeezed Gaussian, D0=D(f)>0 and N(f)=0. The weakly escaping variance estimate in NODAL_MAXIMIZER_COMPACT_CORE_AND_METAPLECTIC_TEST.md gives, after passing to a subsequence with finite residual d>=0,
    D(f_j) -> D0+d,   limsup N(f_j) <= kappa d.
Thus limsup N/D <= kappa d/(D0+d)<kappa for that subsequence. The two branches cover every sequence by subselection and prove the upper bound.

**Sharpness.** Use the opposite Gaussian pair in OPPOSITE_SQUEEZE_DERIVATIVE_SWEEP_OBSTRUCTION.md, but keep the second amplitude small. Write A_L,B_L for its unit-mass packets of fixed opposite squeezes +/-s and standard coherent centers -L,+L, and F=A_L+b B_L for b>0 fixed while L tends to infinity. Their centered H amplitudes have masses h,bh, h=sqrt(cosh s). Weighted separation yields H^2 Var_nu(z)/L² ->4 b h², and the -2H²/L² term vanishes. The physical cross-Wigner envelope modulus has integral g=sqrt(cosh(2s)), frequency 2sqrt(2)L; the autos and the cross envelope have mutually separating centers. Hence
    D/L² -> 4 b cosh(s),
    N/L² -> (8/pi)b sqrt(cosh(2s)),
    M -> 1+b²,
    J -> 1+b²+(4/pi)b sqrt(cosh(2s)).
Indeed Delta on the cross produces -8L² times that cross plus O(L) in L1; the physical sign times the cross converges in integral to its absolute norm by nonoverlap of the autos and cross envelope. The absolute cosine has oscillatory average 2/pi. All envelope estimates hold for each fixed b,s; no uniformity with b tending to zero is needed. Take s→infinity, b_s=exp(-2s), and L(s) large enough so each of the preceding four limits holds to the accuracy needed for the desired ratio (a diagonal choice). Then J/M→1 while N/D→kappa. The states have finite moments at each step; unbounded squeezing and separation matter for the sharpness sequence.

Also, under N>=D>0 the variance threshold gives bounded n. The compactness argument rules out sequences with min W_f/M→0 as well: uniform convergence of W under strong Hilbert convergence and purity again yield a nonnegative Gaussian limit and the same contradiction. In particular these states must attain a genuinely negative parity expectation bounded away from zero, not just possess an arbitrarily shallow negative dip. No magnitude of that pointwise floor is asserted. References: R. Hudson, Rep. Math. Phys. 6 (1974), 249-252, doi:10.1016/0034-4877(74)90007-X; companion local proofs noted above.