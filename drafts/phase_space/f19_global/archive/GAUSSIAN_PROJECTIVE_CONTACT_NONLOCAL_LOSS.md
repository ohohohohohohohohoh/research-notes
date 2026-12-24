# A projective gain-to-gap lower bound for Gaussian perturbation of an actual maximum

Companion to GAUSSIAN_PENCIL_MATCHED_WEDGE_AND_EFFECTIVE_RANK.md. Let $E(g)=SH(g)^2-J(g)\ge0$ for the actual sharp one-mode constant $S$. This note gives a nonlocal necessary gap, not the missing $S=1$ proof. The Gaussian pencil here is a coherent superposition in the original mode, not an OU-parameter distribution.

For finite-$H$ vectors $f,h$ and independent $X,Y\sim {\cal CN}(0,1)$, set
\[
 G(t)=\mathbb E E(Xf+\sqrt t\,Yh),\quad t>0,\quad e(u)=E(f+u h).
\]
Homogeneity and the exact Jacobian for $Y=u X/\sqrt t$ give
\[
 G(t)=\frac{2t^2}{\pi}\int_{\mathbb C}\frac{e(u)}{(t+|u|^2)^3}\,d^2u.                     \tag{1}
\]
Indeed $d^2Y=|X|^2\,d^2u/t$, and $E(X(f+uh))=|X|^2e(u)$. Integration of the resulting $|X|^4$ against the radial exponential produces the stated factor. Integrability follows from $0\le e(u)\le S(H(f)+|u|H(h))^2$. Thus $G(t)/t^2$ is completely monotone: its $k$th alternating derivative is the same positive integral with power $3+k$ and coefficient $(3)_k$. In particular for $0<t<t_0$,
\[
 G(t)\ge(t/t_0)^2G(t_0).
\]
If $G(t)=o(t^2)$ at zero, positivity and continuity force *every* pure state on the entire projective pencil, including $h$, to be an exact maximizer (the zero vector is harmless). This implication does not require smooth nodal sets or reciprocal Husimi weights.

**Strict finite cost for vacuum contamination, wherever the coherent packet is placed.** Suppose $S>1$, $f$ is an actual maximizer with $H(f)=1$, and $h$ any normalized coherent state. Then $H(h)=J(h)=1$, and $\|W(f,h)\|_1=H(f)=1$ by the explicit vacuum cross-Wigner / coherent-amplitude identity and displacement covariance. For $r=|u|\ge1$ triangle and reverse triangle give
\[
 e(u)\ge S(r-1)^2-(S+2r+r^2)=(S-1)r^2-2(S+1)r.
\]
Consequently $e(u)\ge(S-1)r^2/2$ for $r\ge L=4(S+1)/(S-1)$. Integration in (1), using no other values of $e$, proves
\[
 G(t)\ge (S-1)t^2\,\frac{L^2+t/2}{(L^2+t)^2}>0.                                         \tag{2}
\]
For $S\ge1+\delta$ one may replace $S-1$ by $\delta$ and $L$ by $4(2+\delta)/\delta$, uniformly over $f$ and over *every displacement* of $h$. Thus the exact finite-scale Wigner/Husimi integral difference in the companion note for a coherent test must pay a definite nonlocal gap. Unlike a Taylor budget, it explicitly charges remote pure members of the same pencil even if the linearized gain vanishes. There is presently no opposite upper $o(t^2)$ from stationarity of the original $J/H^2$ problem. In particular the earlier $O(t^2)$ terminal loss estimate refers to a different distribution of descendants and cannot be combined with (2) as a contradiction.
