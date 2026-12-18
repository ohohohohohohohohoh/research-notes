# Figure reproduction

Run these commands from this directory with Python 3 and Wolfram Language on the path.

```text
python -m pip install numpy scipy matplotlib
python make_figures.py
wolframscript -file verify_figures.wl
```

The Python script writes the three vector PDFs to `../../figures/` and the plotted data and run metadata to `data/`. Use `--out-dir`, `--data-dir`, and `--bins` for a separate reproduction. The Wolfram script checks the scalar identities below. The manuscript and supplement prove the uniform optimum and the cutoff results.

## Figure 1

Use the dimensionless coordinate $z=X+iY=2\bar\alpha$ with $\hbar=1$. The vacuum Wigner density is $g(X)g(Y)$, with $g(X)=e^{-X^2/2}/\sqrt{2\pi}$. The normalized local state is

$$
\frac{|0\rangle-\epsilon|2\rangle}{\sqrt{1+\epsilon^2}},\qquad \epsilon=0.06.
$$

Its exact Wigner density on $Y=0$ is $g(X)g(0)[1-\sqrt2\epsilon X^2+\epsilon^2 L_2(X^2)]/(1+\epsilon^2)$, where $L_2(v)=1-2v+v^2/2$. The sampled cut is positive, and `verify_figures.wl` checks positivity over the entire displayed interval. The normalized cat is proportional to $|0\rangle+t|a\rangle$ with $a=5.2$, $t=0.035$, coherent-state overlap $e^{-a^2/2}$, and $\eta=1$. The centers in the $X$ coordinate are 0 and $2a$. Panel (b) is the signed normalized density in units of $2\pi W$ with unequally spaced color intervals. The interference and satellite peak coefficients relative to the main diagonal peak are $2t=0.070$ and $t^2=0.001225$. The complete grid is saved in data/fig1_wigner_map.npz, with coordinate arrays X, Y and field two_pi_W indexed [Y,X]. Panel (c) plots the same units at the midpoint. The companion CSV files retain the component values and analytic cuts.

## Figure 2

Each branch uses an input cat proportional to $|0\rangle+t|a\rangle$, with

$$
t=e^{-L},\qquad a^2/2=L+L^{3/4},\qquad L\in\{16,64,256,1024\}.
$$

The amplitude parameter $L=-\log t$ labels the curves. The horizontal coordinate uses the actual trace-one input defect $\mathcal D_{\rm in}$. The vertical coordinate uses the full trace-one output $\mathcal N_\eta=\lVert W_\eta\rVert_1-1$, twice the negative volume. A point on a finite curve evaluates one explicitly specified state. The dashed curve is the limiting optimum in this normalization and may be exceeded by finite curves.

For the unnormalized state, write $m=1+t^2+2t e^{-a^2/2}$, $b=\sqrt\eta\,a$, and $q=\exp[-(1-\eta)a^2/2]$. The exact output density is

$$
W_\eta(x,y)=g(y)\{g(x)+t^2 g(x-2b)+2tq\,g(x-b)\cos(by)\}.
$$

The factor $q$ follows by tracing the two coherent environment states, which have amplitudes 0 and $\sqrt{1-\eta}a$. The trace is $m$. In the shifted coordinate $s=x-b$, define

$$
r(s)=\frac{e^{L-b^2/2-bs}+e^{-L-b^2/2+bs}}{2q},\qquad
H(r)=\frac{\sqrt{1-r^2}-r\arccos r}{\pi}\quad(0\leq r\leq1),
$$

with $H=0$ for $r>1$. The angular average of $(-r-\cos\theta)_+$ for uniform $\theta$ is $H(r)$. Both diagonals enter $r(s)$. The unnormalized numerator divided by $t$ is $4q$ times the integral over $s\sim N(0,1)$ with the true wrapped-Gaussian phase.

For the input, let $O=(1+t-A)/t$, where $A=\int |1+t\exp(-a^2/2+a z)|\,d\gamma(z)$. Set $s=x-a$ and $u=\exp[a s+a^2/2-L]$. The normalized overlap $O$ is the average of $(1+u-|1+u e^{iay}|)/u$ for independent standard normals $s,y$. With uniform phase the average over $y$ becomes $F(u)=(1+u-M(u))/u$, with

$$
M(u)=\frac{2(1+u)}{\pi}E\!\left(\frac{4u}{(1+u)^2}\right).
$$

Here $E$ is the complete elliptic integral of the second kind in the parameter convention. In the computation, $v=\min(u,1/u)\leq1$ and $M(u)=\max(1,u)M(v)$. For $v<10^{-3}$ the series for $(M(v)-1)/v$ uses $v/4+v^3/64+v^5/256$, with omitted magnitude bounded by $v^7/(1-v^2)$. This follows by termwise averaging of the binomial expansion in $v e^{i\theta}$, whose squared coefficients are at most one. With the full wrapped-Gaussian $O$, the physical defect is

$$
\mathcal D_{\rm in}=\frac{t}{m}\big[2(1-O)-2e^{-a^2/2}+t((1-O)^2-1)\big].
$$

The ratio cancels $m$. The logarithm of the defect is calculated before rescaling by $t$, which also preserves the physical defect for $L=1024$ using a decimal exponent.

### Numerical control

For $\sigma Y\bmod 2\pi$ with $Y\sim N(0,1)$, the Fourier coefficients of the normalized phase density are $e^{-n^2\sigma^2/2}$. Consequently the density relative to uniform lies between $1-\varepsilon_\sigma$ and $1+\varepsilon_\sigma$, where

$$
\varepsilon_\sigma=\frac{2e^{-\sigma^2/2}}{1-e^{-3\sigma^2/2}}.
$$

The overlap and negative-part integrands are nonnegative, so multiplying the uniform-phase bounds by these factors encloses the true means. Use $\sigma=a$ for the input and $\sigma=b$ for the output. The uniform-phase integrals have brackets from equally probable Gaussian quantile intervals, including the two infinite tails. The input integrand decreases because $M(u)$ is convex and $M(0)=1$. The output integrand is single-peaked because $r(s)$ has its unique minimum at $L/b$ and $H$ is decreasing. The upper rule uses the peak value in the interval that contains it. Dividing the resulting numerator and denominator brackets gives the vertical error bounds. The horizontal bounds propagate the input-defect bracket through the logarithm.

The inequalities bounding discretization and phase averaging are analytic. Arithmetic and special functions are evaluated in standard double precision with an additive margin of $10^{-9}$ per averaged integral. A half-size quantile grid is checked at all 244 finite parameter points, and adaptive quadrature of the phase averages is checked at 28 points. The maximum deviations from the plotted ratio are $2.24\times10^{-6}$ and $2.23\times10^{-6}$, respectively. The largest vertical bracket radius is $6.73\times10^{-6}$, the largest horizontal bracket radius is $6.52\times10^{-7}$, and the largest wrapped-density relative error bound is $8.14\times10^{-8}$. `fig2_finite_cats.csv` includes the estimated physical defect, its log interval, $\eta$, the numerator and defect brackets in units of $t$, both coordinates and their bounds, and the cross-checks. Run values and software versions are in `parameters_and_errors.json`.

At fixed $\lambda$, the large-$L$ behavior of the same cat family follows from the displayed integrals. As $L\to\infty$, the relation $a^2/2-L=L^{3/4}\gg a$ makes $u\to\infty$ at each fixed $s$. Dominated convergence gives $O\to0$ and $\mathcal D_{\rm in}\sim2t$. Hence $(1-\eta)L\to\lambda$ implies $q\to e^{-\lambda}$. Loss changes $b^2/2$ by $O(1)$, so $r(s)\to0$ for fixed $s$ and the bounded output integrand tends to $H(0)=1/\pi$. The full normalized ratio converges to $e^{-\lambda}$. The uniform optimum follows from the theorem in the paper.

**Suggested caption.** Comparison of the theoretical input-defect crossover $C(\lambda)/(2/\pi)=e^{-\lambda}$ (dashed line) with 244 enclosed double-precision evaluations of finite displaced cats $\propto|0\rangle+e^{-L}|a\rangle$, $a^2/2=L+L^{3/4}$, plotted as $\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})$ versus $\lambda=(1-\eta)\ln(1/\mathcal D_{\rm in})$ on a logarithmic vertical scale. Finite-defect curves can exceed the limiting supremum ($1.00228$ at $L=16,\lambda=0$). Numerical brackets are smaller than the plotted symbols.

### Finite-defect panel (b)

Panel (b) uses `data/fig2_experimental_scale.csv` and `finite_inset.py`, called by `make_figures.py`. Each of 22 rows records the actual trace-one input defect, the transmissivity, the physical lambda, normalized ratio and separate numerical bounds. The chart uses transmissivity on panel (b)'s horizontal axis with the same vertical ordinate $\pi\mathcal N(\mathcal L_\eta\rho)/(2\mathcal D_{\rm in})$. Its two branch amplitudes correspond to the fitted reference sizes in Table I of Gerrits et al. Both the unequal branch weights and the attenuation scan are theoretical. Sec. S4.1 of [the supplement](../../supplement.pdf) gives the two-dimensional cell enclosure and independent 96/48-node angular checks. The maximum excursion to an enclosure endpoint is 0.007343. This panel uses the folded normal at its actual variance.

## Figure 3

The degree cap $M$ applies after displacement to a point of maximum coherent overlap. If $M/\ln(1/\delta)\to c$, the proven limiting optimum is zero for $0\leq c<1$ and $2/\pi$ for $c\geq2$. The construction for $1<c<2$ supplies the lower bound

$$
\frac{2^{2/c}}{\mathrm B(1/2,1-1/c)}.
$$

For this interval, the shaded region covers values above the construction bound and below the universal upper bound. The optimum in this interval and the finer scaling when $c=1$ are open. The construction curve tends to zero as $c\downarrow1$ and $2/\pi$ as $c\uparrow2$. `fig3_cutoff.csv` contains the sampled asymptotic curve and statuses.

Overlaid on this regime diagram are 34 enclosed finite-defect evaluations (`data/fig3_finite_monomials.csv`) of the centered monomial family $h(z)=(z/\sqrt{2U})^{2k}$ ($M=2k$, $U\in\{30,80,240\}$) plotted at actual $c=M/\ln(1/\mathcal D)$. Every point is analytically certified globally centered at the origin ($e^{-1}+(k/(eU))^k<1$ on $s\ge2$ and $(s/(2U))^k<s/2$ on $0<s\le2$). Monotone exponential-weighted Riemann sums on $10^5$ cells plus exact upper incomplete-gamma tails $A(h)Q(k+1,u_{\rm cut})$, $10^{-10}$ floating-point margins, and the Lemma S1 quadratic parity bound $4A(h)^2/(1+\beta^2)$ enclose the exact full Wigner ratio with vertical radius $<0.0014$ (largest quadratic margin $4.32\times10^{-5}$ at $U=30,M=20$). `verify_figures.wl` verifies all 35/35 checks, including 35-digit exact-Laguerre integrations at $U=30$ ($k=10,19,29$).
