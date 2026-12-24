# F19: arbitrary-degree obstruction to induction by Bargmann-root deletion

Let \(P(0)=1\) be a nonconstant polynomial. Use the one-mode Bargmann state \(f_t(z)=P(tz)\), \(t>0\), without normalizing. \(R(f)=J(f)/H(f)^2\) is homogeneous of degree zero. We give counterexamples to root-deletion monotonicity, **not** to F19; all states used here are strictly on the conjectured side. This mathematical note is a working derivation, not a priority claim.

## Result

For every \(n\ge2\), there is a degree-\(n\) polynomial \(P_n(tz)\) whose raw Wigner–Husimi ratio is **strictly larger than that of every nonconstant proper polynomial factor** for every sufficiently small \(t>0\). All choices of root ordering, including choosing the most favorable last root or deleting groups of roots, fail for this family if the intended induction compares \(R(\text{parent})\le R(\text{nonconstant proper factor})\). The constant factor is the coherent vacuum, so comparison with it is simply F19 again. This does not rule out induction using additional state-dependent quantities or directly proving a sign invariant.

In general let \(a=P'(0)\), and let \(p\ge2\) be the order of the first disagreement with its tangent coherent wavefunction: \(P(z)=e^{az}+c z^p+O(z^{p+1})\), \(c\ne0\). Then
\[
 R(P(t\,\cdot))=1-p!(2^{p-1}-1)|c|^2t^{2p}+O_P(t^{2p+2}).
 \tag{1}
\]
For every nonconstant polynomial this \(p\) exists and is at most \(\deg P+1\). This is a statement about one fixed polynomial at a time, not uniform across polynomials or states.

## Proof: exact Gaussian moments and all-orders variance coefficients

In the canonical normalization, \(H(P(t\,\cdot))=\mathbb E|P(tZ)|\), where \(Z=X+iY\) and \(X,Y\) are independent \(N(0,1)\). Meanwhile \(M=\|P(t\,\cdot)\|_2^2=\sum k!|P_k|^2t^{2k}\) in Bargmann coefficients (\(P_k=[z^k]P\)). Write the analytic square root near 0 as \(B(z)=\sqrt{P(z)}=\sum b_j z^j\), \(b_0=1\).

For any fixed \(N\) we have
\[
 H(P(t\,\cdot))=\sum_{k=0}^{N}2^k k!|b_k|^2 t^{2k}+O_{P,N}(t^{2N+2}).
 \tag{2}
\]
Choose \(0<r\) with \(B\) analytic on \(|z|\le2r\). For \(t|Z|\le r\), the circular average of \(|P|=|B|^2\) is the convergent series \(\sum |b_k|^2(t|Z|)^{2k}\); its tail after \(N\) is bounded by \(C(t|Z|)^{2N+2}\) by Cauchy bounds. Outside that region the Gaussian times the polynomial and the finitely many approximation terms has integral \(O(e^{-c_0/t^2})\). Finally \(\mathbb E|Z|^{2k}=2^k k!\). No global convergent series for (2) is asserted unless \(P\) happens to be a perfect square (in which case \(B\) is itself a polynomial, and (2) is exact when all its modes are included).

Set \(w_j=2^{-k}\binom{k}{j}>0\) for \(0\le j\le k\) and \(\xi_j=b_j b_{k-j}/w_j\). As \(P_k=\sum_{j=0}^k b_jb_{k-j}\), (2) gives the identity for formal asymptotic coefficients
\[
 [t^{2k}](H^2-M)=k!\left(\sum_{j=0}^k w_j |\xi_j|^2-\left|\sum_{j=0}^k w_j\xi_j\right|^2\right)\ge0. \tag{3}
\]
For the coherent symbol \(e^{az}\), \(b_j=(a/2)^j/j!\) and \(\xi_j=a^k/k!\) is constant in \(j\). For \(k<p\) this still holds for \(P\); for \(k=p\), \(b_p\) changes from its coherent value by \(c/2\). Since \(p\ge2\), the products change only at \(j=0,p\), by \(c/2\) at each endpoint. Variance is invariant under addition of a constant. Consequently (3) gives the coefficient \(p!(2^{p-1}-1)|c|^2>0\) at order \(2p\).

## Why Wigner negativity is exponentially remote

Let \(\alpha=(q+is)/\sqrt2\). For a Bargmann polynomial \(F\), the Wigner identity in the real phase-space measure \(dq\,ds\) is, up to exchanging \(\alpha\) with its conjugate for the alternative Bargmann convention,
\[
 \pi W_F(q,s)=e^{-2|\alpha|^2}
   \sum_{j=0}^{\deg F}\frac{(-1)^j}{j!}|F^{(j)}(2\alpha)|^2 .
\]
It follows by polarized expansion of the coherent kernels:
\(F(z)=e^{v z}\) yields \(e^{\bar w v}\) for its Bargmann inner product against \(e^{wz}\); displaced parity changes the coherent kernel to \(e^{-2|\alpha|^2+2\alpha v+2\bar\alpha\bar w-v\bar w}\). Differentiate in \(v,\bar w\) and specialize to polynomial symbols (or check the generating series termwise). For \(F=P(t\,\cdot)\), the \(j\)th term has an extra \(t^{2j}\). By continuity, \(|P(z)|\ge1/2\) on some disk \(|z|\le r\). All higher derivatives are uniformly bounded there. Thus the Wigner function is nonnegative for \(|2t\alpha|\le r\) and all sufficiently small \(t\). Outside the disk, for \(0<t\le1\), the absolute integrand is bounded by a fixed polynomial in \(|\alpha|\) times \(e^{-2|\alpha|^2}\). This proves \(0\le J-M=2\int W_-\le C e^{-c_0/t^2}\). Combining with (3) and \(H^2=1+O(t^2)\) proves (1).

## All proper root clusters

Take \(P_n(z)=\sum_{k=0}^{n}z^k/k!\), so \(p=n+1,c=-1/(n+1)!\). Formula (1) gives
\[
  R(P_n(t\,\cdot))=1-\frac{2^n-1}{(n+1)!}t^{2(n+1)}+O_n(t^{2n+4}).
\]
If \(Q\) is a nonconstant proper divisor, normalize \(Q(0)=1\), and write \(m=\deg Q<n\). For \(Q'(0)\ne0\), the tangent exponential has nonzero coefficient of degree \(m+1\), so the first mismatch occurs by \(p_Q\le m+1\). For \(Q'(0)=0\), the tangent exponential is 1, and \(p_Q\le m\). Therefore \(p_Q<n+1\), and (1) proves \(R(Q(t\,\cdot))<R(P_n(t\,\cdot))\) for small \(t\). Up to constants there are finitely many polynomial divisors, so a common \(t_n>0\) works for them all. In fact \(P_n\) has only simple nonzero roots: \(P'_n=P_{n-1}\) and \(P_n-P_{n-1}=z^n/n!\). Hence the obstruction is not an artifact of repeated roots.

**Smallest explicit example.** \(P(z)=(1+z)(1+iz)=P_2((1+i)z)\). Its two deletions have the same \(R=1-\tfrac12t^4+O(t^6)\). The full polynomial has \(R=1-4t^6+O(t^8)\). Its quadratic term in \(\log P\) cancels between the two factors; the cancellation is lost no matter which root is removed.

**Limitation.** Formula (3) establishes nonnegative asymptotic coefficients for the Husimi deficit. It does not compare the Wigner negative mass at a finite scale to their sum, and it does not establish F19 for arbitrary polynomials. In particular the coefficient expansion generally has zero radius after Gaussian integration, despite validity to each fixed order. The small-\(t\) result concerns a family in which the negativity lies in Gaussian tails.

