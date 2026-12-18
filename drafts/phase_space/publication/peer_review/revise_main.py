"""Rebuild the reviewed Letter source from the immutable round-one text."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]
s=(p/"peer_review"/"round1_snapshot"/"main.tex").read_text(encoding="utf8")
def amend(old,new):
    global s
    if s.count(old)!=1: raise ValueError(old)
    s=s.replace(old,new)
amend("superscriptaddress,nofootinbib","superscriptaddress,nofootinbib,floatfix,longbibliography")
amend("any fixed pure loss suppresses","any fixed nonzero loss to a vacuum environment suppresses")
amend("must grow on a logarithmic scale","must grow at least logarithmically in the inverse defect bound")
amend("Gagatsos conjectured a global single-mode bound on Wigner negativity by the excess Husimi entropy and asked whether coherent states at least maximize the corresponding ratio locally",r"Gagatsos conjectured the single-mode inequality $\N\le\D$ in the conventions below and asked whether coherent states locally maximize $(1+\N)/(1+\D)$")
amend("Both densities have unit integral for a trace-one state.",r"On the finite-defect domain both densities have unit integral for trace-one states. Absolute Wigner integrability here follows from the coherent-state parity bound in the supplement.")
amend(r"Consider one mode and a normalized superposition proportional to $\ket0+t\ket a$, with $t>0$ and $a$ real.",r"Consider Gagatsos's normalized superposition proportional to $\ket0+t\ket a$, with $t>0$ and $a$ a real coherent amplitude \cite{Gagatsos2026}. The two-packet Wigner interference pattern is known \cite{KenfackZyczkowski2004}.")
amend("Local perturbation and separated packets. Wigner sections use dimensionless phase-space coordinates. The envelopes in the middle panel are scaled to their own peaks. The fringe section retains its sign. AI-assisted plotting used analytic phase-space expressions.",r"Local and remote interference in $z=X+iY=2\bar\alpha$. (a) Central $Y=0$ cuts for the vacuum and the normalized state proportional to $\ket0-0.06\ket2$. (b) Two diagonal envelopes and the interference envelope for $\ket0+0.035\ket{a}$, $a=5.2$, each scaled to its own peak. (c) Full Wigner cut at $X=a$ in units of the interference-envelope peak. Shading identifies negative fringes. AI-assisted plotting used analytic densities.")
amend("The Supplemental Material gives the distributional comparison",r"The Supplemental Material \cite{SupplementalMaterial} gives the distributional comparison")
amend("with the same pure inputs as in Eq.~(\\ref{eq:pure}),","using the one-mode pure input class defining $B_1(\\delta)$,")
amend("Input-defect crossover. The limiting supremum and finite packet ratios use the normalization $\\pi\\N/(2\\D_{\\rm in})$. Each finite state uses its own input defect in the horizontal coordinate. The points are calculated states. AI-assisted integration and its error estimates are documented with the figure data.",r"Finite cats proportional to $\ket0+e^{-L}\ket a$, $a^2/2=L+L^{3/4}$, compared with the limiting supremum (dashed). For each state the abscissa is $(1-\eta)\log(1/\D_{\rm in})$ and the ordinate is $\pi\N(\Loss_\eta\rho)/(2\D_{\rm in})$. The curves give individual states, and can exceed the dashed line at finite defect. AI-assisted quadrature uses analytic discretization and phase error bounds with a floating-point allowance. Estimated vertical errors are below $7\times10^{-6}$.")
amend("The input $\\rho$ may now be mixed.",r"The input $\rho$ may now be mixed. For $1/2<\eta<1$, the proof gives $\N(\sigma)\le C_\eta\D(\sigma)^{1+a_\eta}$, where $a_\eta=\min\{1/16,(1-\eta)/[2(1+\eta)]\}$. The neighborhood depends on $\eta$ and the exponent is sufficient.")
amend("The output-defect crossover as $\\eta\\to1$ remains undetermined.",r"At $\eta=1$, Eq.~(\ref{eq:pure}) covers pure inputs. The output-defect crossover as $\eta\to1$ remains undetermined.")
amend("These limits set a scale for testing convergence",r"For the smallest signal in Fig.~\ref{fig:loss}, $\D_{\rm in}\simeq3.8\times10^{-445}$. The figure tests the scaling law numerically. It supplies no finite-sample procedure for extracting Wigner negativity from measured heterodyne counts. These limits set a scale for testing convergence")
amend(r"\emph{Methods and data availability.}",r"\emph{Methods.}")
amend("The accompanying review package contains",r"\par\emph{Data availability.}---The accompanying review package contains")
(p/"main.tex").write_text(s,encoding="utf8")
