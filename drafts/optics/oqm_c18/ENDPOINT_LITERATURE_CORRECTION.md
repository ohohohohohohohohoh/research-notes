# C18: an endpoint of Li's sharp Young claim implies the quantum-limited tensor norms

**Status:** conditional literature correction, not a new proof of the sharp Young theorem. AI-assisted working note, 2026-12-23. No claim of priority or independent verification of Li's full proof.

The catalogue [C18](https://openquantumproblems.com/p/C18), in its December 17 progress paragraph, says Li's result gives only a nonsharp bound with a variable-temperature second input. An arbitrary choice of second Schatten order above one need not give a sharp fixed-environment bound, but the order-one endpoint is enough for the stated quantum-limited problem.

## Derivation

Let $B_{g,n}$ be the retained-output bosonic convolution, with $g\in(0,1)$ for an attenuator and $g>1$ for an amplifier. Write $\tau_E$ for the normalized one-mode thermal state of mean photon number $E\ge0$, and

$$h_s(E)=((1+E)^s-E^s)^{1/s}=1/\|\tau_E\|_s.$$

In Li's notation let the desired output order be $r>p>1$, and set the **second input order** $q=1$, so $\delta=1/p+1-1-1/r=1/p-1/r>0$. Theorem 1 of Yonglong Li, [arXiv:2612.28990v1](https://arxiv.org/html/2612.28990v1#S2.SS1), claims

$$
\|B_{g,n}(X,Y)\|_r\le G_0^n\|X\|_p\|Y\|_1,\quad
G_0=\max_{E,F\ge0}\frac{h_p(E)h_1(F)}{h_r(gE+|1-g|F+(g-1)_+)}.
$$

Here the inputs may be arbitrary trace-class operators; Theorem 2 also states the bounded extension to the Schatten spaces. Eq. (1.9) and (1.11) give the output mean and thermal quotient. Section 6.1 explicitly treats unit input order and passage to zero added noise; the theorem is not restricted to both input exponents >1.

Since $h_1(F)=1$, and for $r>1$, $h_r(u)$ is strictly increasing on $u\ge0$ (differentiate its r-th power), every fixed $E$ has its best environment $F=0$. Thus

$$G_0=\max_{E\ge0}\frac{h_p(E)}{h_r(gE+(g-1)_+)}.$$

A finite maximizing E exists by the strict-order decay estimate (1.14). With $Y=|0\rangle\langle0|^{\otimes n}$, its trace norm is one and the convolution becomes the quantum-limited channel $\Phi_g^{\otimes n}$. The claimed inequality gives $\|\Phi_g^{\otimes n}\|_{p\to r}\le G_0^n$. The product $\tau_E^{\otimes n}$ of a maximizing thermal state attains $G_0^n$, by tensor-product norm factorization. In particular, at n=1 the same argument identifies $G_0=\|\Phi_g\|_{p\to r}$. This proves the full pair of C18 tensor-power identities **conditional on Li's Theorem 1**.

For a concrete check, g=1/2, p=3/2, r=2 gives

$$ R(E)=\frac{((1+E)^{3/2}-E^{3/2})^{2/3}}{\sqrt{1+E}}.$$

Setting $x=\sqrt{E/(1+E)}$ makes this $(1-x^3)^{2/3}/\sqrt{1-x^2}$. Its logarithmic derivative has the sign of $x(1-2x+x^3)$, which is positive for $0<x<(\sqrt5-1)/2$ and negative thereafter until 1. The maximizer is E=(sqrt(5)-1)/2, and R=1.0629927363301874; two-mode squared value 1.1299535574907393. Direct grid (100001 means between 0 and 10) gives E=0.618 and R=1.062992736264632. This is a numerical sanity check, not the proof.


A second independent check on the amplifier side uses gain 2, p=2, r=3. Set $t=1+2E\ge1$. The thermal ratio is $\sqrt{t}/(3t^2+3t+1)^{1/3}$, whose log derivative is $(1+t-t^2)/(2t(3t^2+3t+1))$. Its maximum is at $t=(1+\sqrt5)/2$, or $E=(\sqrt5-1)/4$. The single-mode constant is 0.5314963681650937 and the two-mode constant is 0.28248838937268483, in agreement with adjoint duality. This scalar example was also checked on Windows.

## Scope and references

- Li, *The Sharp Quantum Young Inequality for Bosonic Convolution*, v1 dated 17 December 2026 [full primary text](https://arxiv.org/html/2612.28990v1), definitions 1.4–1.7, Theorems 1 and 2, the explicit unit-order argument [Section 6.1](https://arxiv.org/html/2612.28990v1#S6.SS1). The full preprint's correctness itself is not certified here.
- De Palma, Trevisan, Giovannetti and Ambrosio, [review](https://arxiv.org/abs/1803.02360), Conjecture V.4. The original one-mode result is acknowledged by Li.
- Catalogue C18 explicitly asks for the quantum-limited channels for all finite orders 1<p<r; this argument does not need to claim an unproved new theorem or independence from Li. Suggested classification only: claimed solved *as a corollary of the preprint*, pending independent checks of that preprint. A public search of the catalogue issues for C18 on Dec.23 returned a withdrawn submission #65, not an active matching correction; this does not establish novelty.
- An independent AI audit separately derived this endpoint reduction and checked the theorem's exact scope; both checks depend on the same preprint rather than constituting independent proofs of it.

No external issue posted. This note is a working derivation for human review.
