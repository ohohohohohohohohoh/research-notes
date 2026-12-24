# Conditional fourth-flat annihilation-square radial Ward identity

This concerns an actual centered supercritical global F19 maximizer in the zero-trace branch X=0, AND the additional conditional fourth translation flatness Q4=0. It is not an unconditional conclusion or an endpoint proof. Conventions match INDEPENDENT_TRANSPORTED_EULER_FULL_MOVING_HESSIAN_TENSOR_AND_RADIAL_VARIANCE.md.

The new fractional transport row there gives \(M_\sigma(G,F'')=SH c\ell(G)\) at Q4=0, including the test \(G=F''\); hence
\[
K_a=M_\sigma(a^2 f,a^2 f)=J|c|^2.
\]
No quadratic reciprocal Husimi-domain assumption for \(F''\) is used here. Also \(\Re\Delta r_0(nF)=0\), so the exact transported radius identity gives
\[
\Lambda_2=J(h_4-6u+4-|c|^2).
\]

Independent annihilation-both-sides Bopp operator is \(L_-=(|r|^2+1+r\cdot\nabla+\Delta/4)/2\). This sign differs from creation; on vacuum it gives zero as a direct check. Write \(M=|r|^2+1,D=r\cdot\nabla\). Expand
\((M+D+\Delta/4)^2=M^2+MD+DM+D^2+(M\Delta+\Delta M)/4+(D\Delta+\Delta D)/4+\Delta^2/16.\)
Here \(DM=MD+2|r|^2,\ [\Delta,D]=2\Delta\). At regular nodes the exact integrations are
\[
\int\sigma D^2w=4J-2\Lambda_n,\quad
\int\sigma D\Delta w=8N-2C_{\rm rad},
\quad \int\sigma Dw=-2J,\quad \int\sigma |r|^2\Delta w=4J-2\Lambda_2.
\]
They are the same cutoff-justified relations audited for creation. Substitution now yields
\[
4K_a=M_4-4 M_2+2J-2\Lambda_n-\Lambda_2-C_{\rm rad}
               +\int\sigma\Delta^2w/16 .
\]
With \(B=M_\sigma(nf,nf)\) and the exact number identity, subtraction gives
\[
K_a=B-M_2/2+J/2+N/2-\Lambda_n-C_{\rm rad}/4.
\]
In the X=0 branch \(M_2=J(u-1),N=J(u-2), B=A_2-\Lambda_t,\ A_2=J E L_r^2\). Hence
\[
K_a=J E L_r^2-\Lambda_2-C_{\rm rad}/4.
\]
At the further conditional Q4=0, substitute the two exact rows and \(E L_r^2+E L_i^2=h_4-6u+4\) to obtain
\[
\boxed{C_{\rm rad}=-4J E L_i^2.}
\]
This retains the signed physical crossing motion, unlike a mere Hilbert-jet estimate.

Let \(I=E L_i^2\ge0\). Then Cauchy in \(g\,ds\) gives \(16J^2 I^2\le \Lambda_n L_{\rm node}\). The number-direction frozen coefficient from the same prior note reduces, using \(\Lambda_t=\Lambda_2-\Lambda_n\), to \(C=J[(u-2)^2+2I-|c|^2]-\Lambda_n\). Therefore for the actual moving quadratic budget,
\[
0\le C_m(nF)=C-L_{\rm node}/16
\le J[(u-2)^2+2I-|c|^2]-\Lambda_n-J^2I^2/\Lambda_n
\le J[(u-2)^2-|c|^2].
\]
If \(\Lambda_n=0\), the Cauchy inequality forces I=0 and the same final inequality follows directly; otherwise it is the elementary AM-GM estimate. The final right side is \(4J\det(\mathrm{Cov}\nu-I)\ge0\) because actual squeeze Ward and Cramer–Rao give \(\mathrm{Cov}\nu\succeq I\) and \(u,c\) are its trace and anisotropy. Consequently this is not generally a contradiction. Equality when one covariance eigenvalue equals 1 would force the moving number direction to be null and exact proportionality of the normal heat velocity to the radial normal coordinate, another restrictive conditional case. Neither that eigenvalue equality nor Q4=0 is asserted for all actual maxima.

This additional Ward identity may be useful if an optimizer-specific tensor estimate controls the covariance excess or forces quartic translation flatness. It does not remove the genuine radial variance term in the all-correction decomposition.