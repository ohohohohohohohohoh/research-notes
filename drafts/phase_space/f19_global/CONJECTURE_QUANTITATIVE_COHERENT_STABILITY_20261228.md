# A candidate quantitative stability refinement of F19

**Wenrui Ma (UCAS), 28 December 2026.** AI-assisted research conjecture record, not a theorem, independently checked proof, claim of priority, or journal submission.

## Conventions and proposed statement

For a normalized pure single-mode state \(\psi\), with finite Husimi root integral, use the conventions of the [main F19 note](README.md): \([x,p]=i\), \(W_\psi\) and \(Q_\psi\) normalized on the real phase plane, and define

$$
J(\psi)=\int |W_\psi(r)|\,dr,\qquad
T(\psi)=\frac{1}{8\pi}\left(\int\sqrt{Q_\psi(r)}\,dr\right)^2,\qquad
\lambda(\psi)=\sup_{\alpha\in\mathbb C}|\langle\alpha|\psi\rangle|^2.
$$

**Candidate conjecture (quantitative coherent stability).** There exists a universal positive constant \(c\), independent of the normalized pure state, such that

$$
1-\frac{J(\psi)}{T(\psi)}\ge c\,[1-\lambda(\psi)].
$$

Equivalently, for noncoherent pure states, the infimum

$$
c_*=\inf_{\lambda(\psi)<1,\;T(\psi)<\infty}\frac{1-J(\psi)/T(\psi)}{1-\lambda(\psi)}
$$

is strictly positive. No value of the optimal constant is conjectured at present. The statement would imply the non-strict one-mode F19 inequality, with equality only for coherent **pure** states; the established convexity/concavity reduction then gives the non-strict mixed-state inequality. Mixed-state equality/stability is a separate question.

## Relation to prior work

Gagatsos, [arXiv:2611.30969](https://arxiv.org/abs/2611.30969), proposes the sharp F19 inequality and coherent-state equality; that original conjecture is not claimed here. Frank, Nicola and Tilli, [arXiv:2307.14089](https://arxiv.org/abs/2307.14089), establish quantitative stability for the generalized Wehrl bound, a related but different deficit. The present candidate concerns the joint **normalized Wigner–Husimi deficit** rather than the Husimi quantity alone. An initial public literature search located these closely related results but is not a comprehensive novelty check. See also the [catalogue entry F19](https://openquantumproblems.com/p/F19), and the existing [relative-vacuum proximity working note](archive/RELATIVE_VACUUM_COHERENT_METRIC_STABILITY.md), which concerns a different functional.

## Elementary necessary checks

- Coherent states have \(J=T=\lambda=1\). Both sides vanish, as required.
- For a squeezed vacuum of real squeeze magnitude \(r\ne0\), the Wigner function is nonnegative so \(J=1\), the Husimi Gaussian covariance has determinant \(\cosh^2 r\) giving \(T=\cosh r\), and the largest coherent overlap squared is \(\lambda=\operatorname{sech}r\). The quotient defining \(c_*\) equals 1 exactly for this family.
- For the single-photon state, \(\lambda=e^{-1}\), \(T=\pi/2\), and \(J=4e^{-1/2}-1\) by the radial Wigner integral. Therefore any universal constant must satisfy

$$
c\le \frac{1-2(4e^{-1/2}-1)/\pi}{1-e^{-1}}
\approx 0.14570342477.
$$

These checks are necessary, not evidence that all states satisfy the candidate.

## Research directions and possible failure

1. Test the quotient near coherent states along high Fock modes and strongly localized or widely separated coherent packets. It could tend to zero without violating the original F19 inequality.
2. Establish uniform near-coherent control in the appropriate Bargmann norm; Hilbert-norm convergence alone does not supply uniform control of the Husimi root integral.
3. Seek a physical rank-one splitter or signed-Wigner nodal argument for states bounded away from the coherent manifold. Relaxed two-mode counterexamples or finite-dimensional numerics alone do not settle this.
4. Complete a literature and proof review before asserting originality or submitting this candidate anywhere else.

**Status:** open; no proof, no demonstrated universal positive constant, no independently verified counterexample. A dated repository record establishes when this working statement was made available, not scientific priority.
