# One physical state with low-dual tangents on all of its finite moment boundary

Private F19 research, 23 December 2026. This identifies what the necessary tangent condition cannot prove. The example is an actual pure state, not a counterexample to F19 and not claimed stationary.

## Exact example and its moment rectangle

Use physical position and momentum Q,P, lab Bargmann coordinate z=(Q+iP)/sqrt(2), and a fixed vacuum of position profile exp(−x²/2). Modulo normalization and a unit complex phase, the coherent amplitude modulus is
```
a(Q,P) = |∫ ψ(x) exp(−(x−Q)²/2) exp(−iPx) dx|.
```
Let λ>0 and m a positive odd integer. Normalize the pure Schwartz wavefunction ψ(x)=C sech(λx)^m, with positive C. Write a=mλ and b=π/(2λ). The interior of its two-dimensional moment domain, i.e. where ∫ a(Q,P)exp(uQ+vP)dQdP is finite, is exactly (−a,a)×(−b,b). In this example no boundary point belongs to the domain.

Proof of upper bound: for 0<η<b, the complex deformation x→x−i sgn(P)η is legitimate. On such contours |sech(λx−i λη)|≤C_η exp(−λ|x|), uniformly along the real coordinate x. Completing the Gaussian modulus gives
```
a(Q,P) ≤ C'_η exp(−a|Q|−η|P|).
```
Absolute convergence within the rectangle follows. No uniform assertion about C'_η as η→b is required.

Proof of lower bounds: ψ(Q+s) exp(aQ) tends to a positive constant times exp(−as) as Q→+∞, and is bounded by that same function for all Q,s. Gaussian dominated convergence in the defining integral, uniform in P on compact subsets, gives
```
exp(aQ) a(Q,P) → c exp(−P²/2),  c>0.
```
The negative Q side follows by reflection. Thus every point with |u|≥a has divergent moment, including nonzero v (restrict P to a fixed bounded interval). For momentum the analogous formula follows from the exact Fourier transform. With the unnormalized Fourier sign e^(−ikx), Fourier[sech(λx)] is (π/λ) sech(πk/(2λ)), obtained by a rectangle contour of height π/λ enclosing the simple pole at iπ/(2λ), then reflection. Differentiating sech(λx)^m twice shows that increasing the exponent by two multiplies its Fourier transform by ((mλ)²+k²)/(m(m+1)λ²). Thus Fourier[ψ] is a positive polynomial in k² of degree (m−1)/2 times sech(bk). In particular it is asymptotic to c' |k|^(m−1) exp(−b|k|). Using Fourier covariance of the vacuum gives
```
P^(1−m) exp(bP) a(Q,P) → c'' exp(−Q²/2)    as P→+∞,
```
uniformly on bounded Q. Dominated convergence uses the factor (1+|s|)^(m−1) exp(b|s|) times the Gaussian when translating the momentum wavefunction about large P. Hence the thresholds |v|≥b also imply divergence.

## Identification of actual local magnetic tangents on every face

At a physical phase-space center (Q_j,0) with Q_j→+∞ the rescaled position wavefunction is exp(aQ_j)ψ(Q_j+x). Its Bargmann transforms converge locally uniformly (the Gaussian dominates even uniformly on compact complex z) to that of exp(−ax), namely c exp(z²/2−sqrt(2)a z). Choosing a fixed momentum offset displaces this tangent in the transverse direction. At the right face (u,v)=(a,v), |v|≤b, choose centers (Q_j,v), which escape along the +Q supporting normal, including when v=±b is a corner. After the nonzero scalar and phase normalization making the value at zero 1, the limiting unweighted transform, in lab coordinates consistent with positive P as imaginary z, is
```
h(z)=exp(z²/2−βz),     β=sqrt(2)(a−iv).
```
Indeed translation by iv/sqrt(2) adds the purely imaginary coefficient i sqrt(2)v to the original exponent; a change to the other Fourier sign only changes the sign of v. Thus its critical tilt exp(βz)h(z)=exp(z²/2) has peak 1 at 0 and globally bounded normalized amplitude. Reflection gives the left face. Rotating by π/2 and using the actual Fourier asymptotic gives the exact analogue on both momentum faces; the polynomial prefactor is absorbed by the scalar normalization. Every finite boundary point of one physical state consequently admits a nonzero tangent of the prescribed bounded-envelope form, with centers escaping along a supporting normal.

For real c the H-dual norm of the phase of exp(z²/2−cz) is exactly exp(−c²/4) (see MAGNETIC_DILATION_EXPONENTIAL_TAIL_THRESHOLD.md). An added purely imaginary linear exponent is just a transverse magnetic translation of this state and leaves the phase-dual norm invariant. Therefore the displayed face tangents have norm exp(−a²/2) on position faces and exp(−b²/2) on momentum faces. To make both as small as desired, take b arbitrarily large, λ=π/(2b), then choose odd m so large that mλ is also arbitrarily large.

## Logical scope

This makes the *existential* boundary-tangent condition (at every boundary point there exists a low-dual tangent) compatible with a finite moment domain, even for pure physical inputs and even at arbitrarily stringent positive norm thresholds. It does not establish that all other remote limits are low-dual, nor that any such state obeys the full Euler equation of an extremizer. Neither a global F19 proof nor a counterexample follows. Further progress must use additional information about the sign-Wigner Euler functional, about all remote sequences, or about the compact core.