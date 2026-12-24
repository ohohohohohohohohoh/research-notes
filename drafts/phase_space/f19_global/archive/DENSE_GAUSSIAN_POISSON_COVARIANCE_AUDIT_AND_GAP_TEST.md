# Independent dense-Gaussian Poisson audit: algebraic reciprocal covariance and a macroscopic gap test

Companion to DENSE_GAUSSIAN_COHERENT_ARRAY_POISSON_SHARP_THEOREM.md (source SHA E0DA8D0C596D5FBF1E3959C56F4F3FA2588017C9DAFE92F7B2417AA9B1CBF995). The ordered Gaussian-array theorem, including Poisson normalization, signed wavepacket completion and the local-cap branch, passes independent verification. This note adds an exact complex covariance identity and explicitly records the practical noncoherent-Gaussian-gap part, not a theorem on arbitrary lattice coefficients.

## 1. Direct algebraic formula for the full reciprocal covariance

Use the notation of the source: $A=B+aa^T$, $u=a+ib$, $C=1-u^TA^{-1}u$, $A$ complex symmetric, $\Re B>0$, all $a,b$ real. The Poisson sideband coefficient magnitudes have reciprocal covariance
\[
 D=\Re A^{-1}-r r^T/C_R,\qquad r=\Re(i A^{-1}u),\quad C_R=\Re C .
\]
Write $A=R+iL$, with $R=\Re B+aa^T$ real symmetric positive definite and $L=\Im B$ real symmetric, and $A^{-1}=P+iQ$. By whitening $R$ and orthogonally diagonalizing $R^{-1/2}LR^{-1/2}$ one obtains the exact identities
\[
 P>0,\quad P^{-1}=R+L R^{-1}L,\quad
 P^{-1}Q=-L R^{-1},\quad P+QP^{-1}Q=R^{-1}.                    \tag{1}
\]
For example in whitened coordinates the ordinary scalar real/imaginary inverse factors are $(1+\lambda^2)^{-1}$ and $-\lambda(1+\lambda^2)^{-1}$, which proves all four identities after conjugation.

Then $r=-(Pb+Qa)$ and
\[
 C_R=1-a^TPa+b^TPb+2a^TQb,\qquad
 C_R-r^TP^{-1}r=1-a^T R^{-1}a
                =\frac{1}{1+a^T(\Re B)^{-1}a}>0.              \tag{2}
\]
The last identity is the elementary rank-one inverse formula for $R=\Re B+aa^T$. Thus both $C_R>0$ and $D>0$ follow directly by a scalar Schur complement. In particular the source's argument using nonzero continuum Bochner Gaussian and the vector-valued Riemann–Lebesgue lemma is independently justified by an entirely algebraic one. Applying the same rank-one inverse identity to $D$ gives the transparent full complex criterion
\[
 \boxed{D^{-1}
   =R+L R^{-1}L+
      \bigl(1+a^T(\Re B)^{-1}a\bigr)
        (b-L R^{-1}a)(b-L R^{-1}a)^T.}                         \tag{3}
\]
This works in arbitrary label dimension, with all phase correlations in the source's original complex symmetric Gaussian coefficient class. The simple real-$B$ two-dimensional formula in the original note is its special case. No condition on physical generator independence is used in (1)–(3).

## 2. Practical sufficient gap test for a non-near-coherent Gaussian base

Let the exact Poisson decomposition after common scalar normalization be $f=g_C+h$ with the base normalized Gaussian $g_C$, and $\tau=\sum_{k\ne0}\exp(-\pi^2 k^T D k)$ as in the source. All normalized sidebands are physical displacements of the same base, so $H(h)\le \tau H(g_C)$ and $\|h\|_2\le\tau$. The Gaussian's coherent peak is $t_0^2=2\sqrt{C_R}/|1+C|$ and $H(g_C)^2=1/t_0^2$, $J(g_C)=1$. Write $\Delta=1-t_0^2$.

The same audited triangle comparison gives the exact sufficient lower bound, whenever $\tau<1$,
\[
 H(f)^2-J(f)\ge H(g_C)^2\,[\Delta-2(1+\sqrt2)\tau-(\sqrt2-1)\tau^2].
                                                                    \tag{4}
\]
Thus one need not require the source's extremely small $\eta_0/128$ sideband budget if the base already has a strict Gaussian F19 gap. Any
\[
 2(1+\sqrt2)\tau+(\sqrt2-1)\tau^2<\Delta
\]
is a genuine strict certificate, independent of the trace-radius theorem. In particular, for label dimension at most two, **$\lambda_{\min}(D)\ge1/2$ and $\Delta\ge1/5$ already suffice**. To check, the source Gaussian lattice sum estimate gives $\tau\le[1+2q/(1-q)]^2-1$ with $q=e^{-\pi^2/2}<.008$. Hence $\tau<.033$ and the left side in (4) is below $.160<.2$. This is an adaptive dense-array subset with moderately sized reciprocal sidebands, not merely a microscopic near-coherent cap.

For example a real centered Gaussian base with $C_R\le1/4$ or $C_R\ge4$ has $\Delta\ge1/5$; a nonzero chirp can only decrease the coherent peak for fixed $C_R$. Accordingly the criterion applies to any source configuration achieving both such squeezing/gap and $D^{-1}\preceq2I$ by (3). In the one-dimensional unchirped dense comb $B=b_0>0$, $a=a_0$, $b=0$, take $b_0/(b_0+a_0^2)\le1/4$ and $b_0+a_0^2\le2$. Arbitrarily large packet count and overlapping centers are still allowed. The original tiny-sideband theorem handles all base squeezes uniformly by its separate independently audited coherent-radius branch.

No comparison for arbitrary phases beyond those encoded by the single complex symmetric Gaussian coefficient matrix, or arbitrary superpositions of several such certified profiles, follows from this addendum.
