"""Generate the article's vector figures and the underlying numerical tables."""

import argparse
import csv
import json
from decimal import Decimal, localcontext
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from matplotlib.colors import SymLogNorm
from finite_inset import make_table
from scipy.integrate import quad
from scipy.special import betaln, ellipe, gammaincc, gammaln, ndtri


HERE = Path(__file__).resolve().parent
VACUUM, LOCAL, FRINGE, WEAK = "#334155", "#2463A4", "#007D75", "#A8572A"
ROUNDING_MARGIN = 1e-9
LOG_WEIGHTS = (16, 64, 256, 1024)
LAMBDA_GRID = np.linspace(0.0, 4.5, 61)


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(fields)
        writer.writerows(rows)


def save(fig, out, number):
    fig.savefig(out / f"fig{number}.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def panel(ax, label, title):
    ax.text(-0.01, 1.07, f"({label})", transform=ax.transAxes, weight="bold", va="bottom")
    ax.text(0.12, 1.07, title, transform=ax.transAxes, weight="bold", va="bottom")


def plot_mechanism(out, data):
    epsilon, a, t = 0.06, 5.2, 0.035
    fig, axes = plt.subplots(3, 1, figsize=(3.4, 4.38), layout="constrained")

    x = np.linspace(-3, 3, 601)
    vac = np.exp(-x**2 / 2)
    # The exact Fock Wigner polynomial for (|0>-eps|2>)/sqrt(1+eps^2).
    fock_polynomial = 1 - np.sqrt(2) * epsilon * x**2 + epsilon**2 * (1 - 2*x**2 + x**4/2)
    local = vac * fock_polynomial / (1 + epsilon**2)
    write_csv(data / "fig1_local.csv", ("X", "2pi_W_vac", "2pi_W_local"), zip(x, vac, local))
    ax = axes[0]
    panel(ax, "a", "Fixed Fock perturbation")
    ax.plot(x, vac, "--", color=VACUUM, lw=1.35, label=r"$|0\rangle$")
    ax.plot(x, local, color=LOCAL, lw=1.35, label=r"$\propto |0\rangle-\varepsilon |2\rangle$")
    ax.set(xlabel=r"$X$ at $Y=0$", ylabel=r"$2\pi W$", xlim=(-3.05, 3.05), ylim=(-0.035, 1.12))
    ax.set_yticks([0, 0.5, 1])
    ax.legend(loc="upper right", bbox_to_anchor=(1.02, 1.04), fontsize=7.5,
              handlelength=1.25, handletextpad=0.35, labelspacing=0.2, borderaxespad=0.1)

    x = np.linspace(-2.8, 2*a+2.8, 801)
    mass = 1 + t*t + 2*t*np.exp(-a*a/2)
    vacuum, cross, weak = (np.exp(-(x-center)**2/2) for center in (0, a, 2*a))
    write_csv(data / "fig1_envelopes.csv",
              ("X", "vacuum_own_peak", "cross_own_peak", "weak_packet_own_peak",
               "2pi_W_vacuum", "2pi_W_cross_envelope", "2pi_W_weak_packet"),
              zip(x, vacuum, cross, weak, vacuum/mass, 2*t*cross/mass, t*t*weak/mass))
    ax = axes[1]
    panel(ax, "b", "Signed Wigner distribution")
    ymap = np.linspace(-3.3, 3.3, 331)
    ycol = ymap[:, None]
    field = np.exp(-ycol*ycol/2)*(vacuum + t*t*weak + 2*t*cross*np.cos(a*ycol))/mass
    np.savez_compressed(data / "fig1_wigner_map.npz", X=x,Y=ymap, two_pi_W=field)
    levels = [-.1,-.05,-.02,-.005,-.001,-.0002,0,.0002,.001,.005,.02,.05,.1,.3,.6,1.01]
    im=ax.contourf(x,ymap,field,levels=levels,cmap="RdBu_r",
                   norm=SymLogNorm(linthresh=.001,vmin=-1,vmax=1))
    bar=fig.colorbar(im,ax=ax,ticks=[-.05,0,.05,1.01],pad=.02)
    bar.ax.set_yticklabels(["−.05","0",".05","1"])
    bar.ax.tick_params(labelsize=7)
    bar.set_label(r"$2\pi W$",fontsize=8)
    ax.set(xlabel=r"$X$",ylabel=r"$Y$",xticks=[0,a,2*a],xticklabels=["0","$a$","$2a$"],
           yticks=[-2,0,2])
    y = np.linspace(-3, 3, 1201)
    cross = np.exp(-y*y/2) * np.cos(a*y)
    diag = np.exp(-(a*a+y*y)/2) * (1+t*t)/(2*t)
    scaled = diag + cross
    whole = (2*t/mass)*scaled
    write_csv(data / "fig1_midpoint.csv", ("Y", "2pi_W_cat", "W_cat_over_cross_peak"),
              zip(y, whole, scaled))
    ax = axes[2]
    panel(ax, "c", "Midpoint Wigner fringes")
    ax.axhline(0, color="#84909C", lw=0.75)
    ax.plot(y, whole, color=FRINGE, lw=1.35)
    ax.fill_between(y, 0, whole, where=whole < 0, color=FRINGE, alpha=0.23, interpolate=True)
    ax.set(xlabel=r"$Y$ at $X=a$", ylabel=r"$2\pi W$", ylim=(-.075, .08))
    ax.set_yticks([-.05,0,.05])
    save(fig, out, 1)
    return {"epsilon": epsilon, "cat_a": a, "cat_t": t, "eta": 1.0,
            "minimum_local_cut_W_times_2pi": float(local.min()),
            "minimum_midpoint_cut_W_times_2pi": float(whole.min())}


def phase_error(variance_over_two):
    """Bound the fractional density error of a wrapped Gaussian vs uniform phase."""
    return 2 * np.exp(-variance_over_two) / (-np.expm1(-3*variance_over_two))


def overlap_at_point(s, log_t_inverse, a):
    """Uniform-phase normalized overlap integrand with Gaussian centered at a."""
    log_r = a*s + a*a/2 - log_t_inverse
    small = np.exp(-np.abs(log_r))
    # The angular expectation is (2/pi)(1+small) E(4 small/(1+small)^2).
    mean_minus_one = (2/np.pi) * (1+small) * ellipe(4*small/(1+small)**2) - 1
    quotient = np.divide(mean_minus_one, small, out=np.zeros_like(small), where=small >= 1e-3)
    series = small*(1/4 + small**2*(1/64 + small**2/256))
    slope = np.where(small < 1e-3, series, quotient)
    return np.exp(-np.maximum(0, log_r)) * (1-slope)


def negative_at_point(s, log_t_inverse, b, log_q):
    """Uniform angular average of (-threshold - cos(phase))_+."""
    log_left = log_t_inverse - b*b/2 - b*s
    log_right = -log_t_inverse - b*b/2 + b*s
    log_threshold = np.logaddexp(log_left, log_right) - np.log(2) - log_q
    threshold = np.exp(np.minimum(0, log_threshold))
    return (np.sqrt((1-threshold)*(1+threshold)) - threshold*np.arccos(threshold)) / np.pi


def defect_scaled(overlap, log_t_inverse, energy):
    increment = 1 - overlap
    t = np.exp(-float(log_t_inverse))
    return 2*increment - 2*np.exp(-energy) + t*(increment**2 - 1)


def overlap_bounds(grid, log_t_inverse, a, energy):
    # The function is decreasing. Each quantile interval has the same mass.
    values = overlap_at_point(grid, log_t_inverse, a)
    frac_error = phase_error(energy)
    return ((values[1:].mean()-ROUNDING_MARGIN)*(1-frac_error),
            (values[:-1].mean()+ROUNDING_MARGIN)*(1+frac_error))


def negative_bounds(grid, log_t_inverse, b, energy_out, log_q):
    values = negative_at_point(grid, log_t_inverse, b, log_q)
    lower = np.minimum(values[:-1], values[1:]).mean()
    upper_values = np.maximum(values[:-1], values[1:])
    peak_s = log_t_inverse / b
    peak_cell = np.searchsorted(grid, peak_s) - 1
    upper_values[peak_cell] = negative_at_point(peak_s, log_t_inverse, b, log_q)
    frac_error = phase_error(energy_out)
    return (max(0, lower-ROUNDING_MARGIN)*(1-frac_error),
            (upper_values.mean()+ROUNDING_MARGIN)*(1+frac_error))


def independent_quadrature(log_t_inverse, a, b=None, log_q=None):
    gauss = np.sqrt(2*np.pi)
    if b is None:
        crossover = (log_t_inverse-a*a/2)/a
        integrand = lambda s: np.exp(-s*s/2) * overlap_at_point(s, log_t_inverse, a)/gauss
        parts = (-np.inf, crossover, np.inf)
    else:
        peak = log_t_inverse/b
        height = b*b/2+log_q
        width = (height + np.log1p(np.sqrt(-np.expm1(-2*height))))/b
        integrand = lambda s: np.exp(-s*s/2) * negative_at_point(s, log_t_inverse, b, log_q)/gauss
        parts = (peak-width, peak, peak+width)
    return sum(quad(integrand, left, right, epsabs=2e-12, epsrel=2e-11)[0]
               for left, right in zip(parts, parts[1:]))


def decimal_quantity(log_quantity):
    """Retain exponentially small positive defects below floating-point range."""
    with localcontext() as context:
        context.prec = 17
        return str(Decimal(str(log_quantity)).exp())


def plot_crossover(out, data, bins):
    grid = ndtri(np.linspace(0, 1, bins+1))
    coarse_grid = grid[::2]
    fig, (ax, ins) = plt.subplots(
        2, 1, figsize=(3.4, 3.62),
        gridspec_kw={"height_ratios": [1.35, 1.0], "hspace": 0.56},
    )
    fig.subplots_adjust(left=0.22, right=0.97, top=0.83, bottom=0.11)
    ax.plot(LAMBDA_GRID, np.exp(-LAMBDA_GRID), lw=1.55, ls="--", color=VACUUM,
            label=r"Limit $e^{-\lambda}$", zorder=5)
    rows = []
    max_halfwidth, max_lambda_halfwidth, max_coarse_diff, max_quad_diff, max_phase = (0.0,)*5
    for log_t_inverse, color, marker in zip(LOG_WEIGHTS, (WEAK, LOCAL, FRINGE, "#734687"),
                                            ("s", "o", "^", "d")):
        energy = log_t_inverse + log_t_inverse**0.75
        a = np.sqrt(2*energy)
        log_mass = np.log1p(np.exp(-2.0*log_t_inverse) + 2*np.exp(-log_t_inverse-energy))
        overlap_lo, overlap_hi = overlap_bounds(grid, log_t_inverse, a, energy)
        overlap_quad = independent_quadrature(log_t_inverse, a)
        assert overlap_lo <= overlap_quad <= overlap_hi
        denom_lo = defect_scaled(overlap_hi, log_t_inverse, energy)
        denom_hi = defect_scaled(overlap_lo, log_t_inverse, energy)
        denom = (denom_lo + denom_hi)/2
        assert 0 < denom_lo <= denom_hi
        log_delta_lo = -log_t_inverse + np.log(denom_lo) - log_mass
        log_delta = -log_t_inverse + np.log(denom) - log_mass
        log_delta_hi = -log_t_inverse + np.log(denom_hi) - log_mass
        overlap_coarse = np.mean(overlap_bounds(coarse_grid, log_t_inverse, a, energy))
        denom_coarse = defect_scaled(overlap_coarse, log_t_inverse, energy)
        estimates = []
        for step, lam in enumerate(LAMBDA_GRID):
            loss = lam / (-log_delta)
            eta = 1-loss
            b = np.sqrt(eta)*a
            log_q = -loss*energy
            energy_out = eta*energy
            neg_lo, neg_hi = negative_bounds(grid, log_t_inverse, b, energy_out, log_q)
            neg = (neg_lo + neg_hi)/2
            prefactor = 2*np.pi*np.exp(log_q)
            ratio_lo, ratio_hi = prefactor*neg_lo/denom_hi, prefactor*neg_hi/denom_lo
            ratio = prefactor*neg/denom
            neg_coarse = np.mean(negative_bounds(coarse_grid, log_t_inverse, b, energy_out, log_q))
            ratio_coarse = prefactor*neg_coarse/denom_coarse
            quad_ratio = ""
            if step % 10 == 0:
                neg_quad = independent_quadrature(log_t_inverse, a, b, log_q)
                assert neg_lo <= neg_quad <= neg_hi
                quad_ratio = prefactor*neg_quad/defect_scaled(overlap_quad, log_t_inverse, energy)
                assert ratio_lo <= quad_ratio <= ratio_hi
                max_quad_diff = max(max_quad_diff, abs(quad_ratio-ratio))
            estimates.append(ratio)
            max_halfwidth = max(max_halfwidth, ratio-ratio_lo, ratio_hi-ratio)
            max_lambda_halfwidth = max(max_lambda_halfwidth, loss*(log_delta_hi-log_delta),
                                       loss*(log_delta-log_delta_lo))
            max_coarse_diff = max(max_coarse_diff, abs(ratio-ratio_coarse))
            max_phase = max(max_phase, phase_error(energy_out), phase_error(energy))
            rows.append((log_t_inverse, a, energy, decimal_quantity(log_delta), log_delta,
                         log_delta_lo, log_delta_hi, eta, lam, -loss*log_delta_hi, -loss*log_delta_lo,
                         np.exp(log_q), overlap_lo, overlap_hi, denom, denom_lo, denom_hi,
                         4*np.exp(log_q)*neg, 4*np.exp(log_q)*neg_lo, 4*np.exp(log_q)*neg_hi,
                         ratio, ratio_lo, ratio_hi, ratio_coarse, quad_ratio, np.exp(-lam)))
        ax.plot(LAMBDA_GRID, estimates, lw=1.2, color=color, marker=marker, ms=3.1,
                markevery=10, label=rf"$L={log_t_inverse}$")
    write_csv(data / "fig2_finite_cats.csv", (
        "L_log_inverse_amplitude", "a", "a_squared_over_2", "input_defect_trace_one", "log_input_defect",
        "log_input_defect_lo", "log_input_defect_hi", "eta", "lambda", "lambda_lo", "lambda_hi",
        "coherence_factor_q", "overlap_over_t_lo", "overlap_over_t_hi", "D_unnormalized_over_t",
        "D_unnormalized_over_t_lo", "D_unnormalized_over_t_hi", "N_unnormalized_over_t",
        "N_unnormalized_over_t_lo", "N_unnormalized_over_t_hi", "normalized_ratio",
        "normalized_ratio_lo", "normalized_ratio_hi", "normalized_ratio_half_grid",
        "normalized_ratio_adaptive_crosscheck", "exp_minus_lambda"), rows)
    ax.set(xlabel=r"$\lambda=(1-\eta)\ln(1/\mathcal{D}_{\rm in})$",
           ylabel=r"$\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})$",
           xlim=(-0.05, 4.55), ylim=(0.0001, 1.9), yscale="log")
    ax.set_xticks([0, 1, 2, 3, 4])
    ax.set_yticks([0.0001, 0.001, 0.01, 0.1, 1], ["0.0001", "0.001", "0.01", "0.1", "1"])
    ax.grid(axis="y", color="#D9E0E6", lw=0.65)
    ax.text(-0.01, 1.33, "(a)", transform=ax.transAxes, weight="bold", va="bottom")
    ax.text(0.11, 1.33, "Asymptotic input-defect crossover", transform=ax.transAxes, weight="bold", va="bottom")
    ax.legend(loc="lower center", bbox_to_anchor=(0.49, 1.02), ncols=3, fontsize=7.1,
              handlelength=1.45, columnspacing=0.8, borderaxespad=0)
    rows_inset = make_table(data)
    for alpha, col, mk in [(1.32, LOCAL, "o"), (1.76, WEAK, "s")]:
        series = [row for row in rows_inset if row["alpha_symmetric"] == alpha]
        ins.plot([r["eta"] for r in series], [r["scaled_ratio"] for r in series], color=col,
                 marker=mk, ms=2.8, lw=1.2, label=rf"$a/2={alpha:.2f}$")
    ins.axhline(1.0, color=VACUUM, lw=0.8, ls="--", alpha=0.65)
    ins.set(xlim=(0.49, 1.01), ylim=(-0.05, 1.15), xticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
            yticks=[0, 0.5, 1.0])
    ins.set_xlabel(r"Transmissivity $\eta$", fontsize=8.4, labelpad=2)
    ins.set_ylabel(r"$\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})$", fontsize=8.4)
    ins.grid(axis="y", color="#D9E0E6", lw=0.65)
    ins.text(-0.01, 1.06, "(b)", transform=ins.transAxes, weight="bold", va="bottom")
    ins.text(0.11, 1.06, "Finite-defect optical-cat scale", transform=ins.transAxes, weight="bold", va="bottom")
    ins.legend(loc="upper left", bbox_to_anchor=(0.01, 0.91), fontsize=7.6,
               handlelength=1.4, labelspacing=0.2, borderaxespad=0.2)
    save(fig, out, 2)
    return {"L_values": LOG_WEIGHTS, "lambda_min": float(LAMBDA_GRID[0]),
            "lambda_max": float(LAMBDA_GRID[-1]), "points_per_curve": len(LAMBDA_GRID),
            "quantile_bins": bins, "rounding_margin_per_expectation": ROUNDING_MARGIN,
            "largest_ratio_enclosure_radius": max_halfwidth,
            "largest_lambda_enclosure_radius": max_lambda_halfwidth,
            "largest_half_grid_ratio_change": max_coarse_diff,
            "largest_adaptive_ratio_change_at_checked_points": max_quad_diff,
            "largest_relative_wrapped_gaussian_density_error": max_phase}


def evaluate_centered_monomial(U, k):
    """Evaluate centered h(z)=(z/sqrt(2U))^(2k) with monotone Riemann + Lemma S1 enclosures."""
    log_beta2 = gammaln(2 * k + 1) - 2 * k * np.log(2 * U)
    beta2 = float(np.exp(log_beta2)) if log_beta2 > -700 else 0.0
    log_Ah = gammaln(k + 1) - k * np.log(U)
    # Analytic global centering bound: max_{s>0} e^{-s/2}(1+(s/(2U))^k) <= e^{-1} + (k/(eU))^k < 1.
    ctr_bound = float(np.exp(-1.0) + np.exp(k * (np.log(k) - 1.0 - np.log(U))))
    assert k >= 2 and U >= 2 and ctr_bound < 1.0, (U, k, ctr_bound)

    y_cut = max(70.0, 2 * k - U + 90.0)
    u_cut = U + y_cut
    edges = np.unique(np.concatenate([
        np.linspace(-U, max(-U, -35.0), 4001),
        np.linspace(max(-U, -35.0), 45.0, 80001),
        np.linspace(45.0, y_cut, 16001),
    ]))
    dy = np.diff(edges)
    ya = edges[:-1]
    ua, ub = U + ya, U + edges[1:]

    def weight_phi(y_ref, dy_arr, u_phi):
        out = np.zeros_like(u_phi)
        pos = u_phi > 0
        up = u_phi[pos]
        yr = y_ref[pos]
        fac = -np.expm1(-dy_arr[pos])
        lw = k * np.log(up / U)
        small = np.exp(-np.abs(lw))
        m1 = np.where(
            small < 1e-3,
            small * small * (0.25 + small * small * (1.0 / 64.0 + small * small / 256.0)),
            (2.0 / np.pi) * (1.0 + small) * ellipe(4.0 * small / (1.0 + small) ** 2) - 1.0,
        )
        out[pos] = np.where(
            lw <= 0.0,
            np.exp(-yr) * fac * m1,
            np.exp(-yr + lw) * fac * (1.0 + m1) - np.exp(-yr) * fac,
        )
        return out

    tail_H = float(np.exp(log_Ah + U) * gammaincc(k + 1, u_cut))
    eU_Am1_lo = max(0.0, float(np.sum(weight_phi(ya, dy, ua))) - 1e-10)
    eU_Am1_hi = float(np.sum(weight_phi(ya, dy, ub))) + tail_H + 1e-10
    eU_beta2 = float(np.exp(log_beta2 + U)) if (log_beta2 + U) > -700 else 0.0
    eU_D_lo = (2.0 * eU_Am1_lo + np.exp(-U) * eU_Am1_lo ** 2 - eU_beta2) / (1.0 + beta2)
    eU_D_hi = (2.0 * eU_Am1_hi + np.exp(-U) * eU_Am1_hi ** 2 - eU_beta2) / (1.0 + beta2)
    assert 0.0 < eU_D_lo <= eU_D_hi
    log_D_lo = -U + np.log(eU_D_lo)
    log_D_hi = -U + np.log(eU_D_hi)

    y_thr = U * (2.0 ** (-1.0 / k) - 1.0)
    nedges = np.unique(np.concatenate([
        np.linspace(y_thr, max(y_thr + 1.0, 45.0), 80001),
        np.linspace(max(y_thr + 1.0, 45.0), y_cut, 16001),
    ]))
    ndy = np.diff(nedges)
    nya = nedges[:-1]
    nua, nub = U + nya, U + nedges[1:]

    def weight_g(y_ref, dy_arr, u_val):
        lw = k * np.log(u_val / U)
        pos = lw > -np.log(2.0)
        out = np.zeros_like(u_val)
        lwp = lw[pos]
        rp = np.exp(-np.log(2.0) - lwp)
        fac = -np.expm1(-dy_arr[pos])
        ang = (np.sqrt((1.0 - rp) * (1.0 + rp)) - rp * np.arccos(rp)) / np.pi
        out[pos] = 4.0 * np.exp(-y_ref[pos] + lwp) * fac * ang
        return out

    eU_I1_lo = max(0.0, float(np.sum(weight_g(nya, ndy, nua))) - 1e-10)
    eU_I1_hi = float(np.sum(weight_g(nya, ndy, nub))) + (4.0 / np.pi) * tail_H + 1e-10
    # Lemma S1 quadratic parity bound: |N_exact - I1/(1+beta2)| <= 4 A(h)^2 / (1+beta2).
    eU_quad = float(np.exp(np.log(4.0) + 2.0 * log_Ah + U - np.log1p(beta2))) if (2.0 * log_Ah + U) > -700 else 0.0
    eU_N_lo = max(0.0, eU_I1_lo / (1.0 + beta2) - eU_quad)
    eU_N_hi = eU_I1_hi / (1.0 + beta2) + eU_quad
    ratio_lo = eU_N_lo / eU_D_hi
    ratio_hi = eU_N_hi / eU_D_lo

    # Independent adaptive quadrature cross-check for center values.
    def husimi_y(y):
        u = U + y
        if u <= 0.0:
            return 0.0
        lw = k * np.log(u / U)
        small = np.exp(-abs(lw))
        m1 = (
            small * small * (0.25 + small * small * (1.0 / 64.0 + small * small / 256.0))
            if small < 1e-3
            else (2.0 / np.pi) * (1.0 + small) * ellipe(4.0 * small / (1.0 + small) ** 2) - 1.0
        )
        return np.exp(-y) * m1 if lw <= 0.0 else np.exp(-y + lw) * (1.0 + m1) - np.exp(-y)

    def neg_y(y):
        u = U + y
        if u <= 0.0:
            return 0.0
        lw = k * np.log(u / U)
        if lw <= -np.log(2.0) or lw > 500.0:
            return 0.0
        rp = np.exp(-np.log(2.0) - lw)
        return 4.0 * np.exp(-y + lw) * (np.sqrt((1.0 - rp) * (1.0 + rp)) - rp * np.arccos(rp)) / np.pi

    qpts = sorted(set([-U, max(-U, -35.0), max(-U, k - U), max(-U, 2 * k - U), 0.0, 30.0, y_cut, np.inf]))
    eU_Am1_q = sum(quad(husimi_y, a0, b0, epsabs=1e-13, epsrel=1e-11)[0] for a0, b0 in zip(qpts[:-1], qpts[1:]))
    eU_D_q = (2.0 * eU_Am1_q + np.exp(-U) * eU_Am1_q ** 2 - eU_beta2) / (1.0 + beta2)
    nqpts = sorted(set([y_thr, max(y_thr + 1.0, 0.0), 30.0, y_cut, np.inf]))
    eU_I1_q = sum(quad(neg_y, a0, b0, epsabs=1e-13, epsrel=1e-11)[0] for a0, b0 in zip(nqpts[:-1], nqpts[1:]))
    ratio_q = (eU_I1_q / (1.0 + beta2)) / eU_D_q
    log_D_q = -U + np.log(eU_D_q)
    assert eU_D_lo <= eU_D_q <= eU_D_hi
    assert ratio_lo <= ratio_q <= ratio_hi
    c_q = (2 * k) / (-log_D_q)
    c_lo = (2 * k) / (-log_D_lo)
    c_hi = (2 * k) / (-log_D_hi)
    return {
        "U": U, "M": 2 * k, "k": k, "centering_bound": ctr_bound,
        "defect_decimal": decimal_quantity(log_D_q), "log_defect": log_D_q,
        "log_defect_lo": log_D_lo, "log_defect_hi": log_D_hi,
        "c_actual": c_q, "c_lo": c_lo, "c_hi": c_hi,
        "ratio": ratio_q, "ratio_lo": ratio_lo, "ratio_hi": ratio_hi,
        "lemma_s1_quad_margin_over_D": eU_quad / eU_D_lo,
        "ratio_enclosure_radius": max(ratio_q - ratio_lo, ratio_hi - ratio_q),
    }


def plot_cutoff(out, data):
    sharp = 2/np.pi
    c = np.linspace(1, 2, 351)
    q = 2/c
    bound = np.exp(q*np.log(2) - betaln(0.5, 1-q/2))
    write_csv(data / "fig3_cutoff.csv", ("c", "lower_bound", "upper_bound", "status"),
              [(0, 0, 0, "proven_zero_for_c_less_than_1"), (1, 0, sharp, "open_endpoint")]
              + [(ci, low, sharp, "construction_lower_bound_only") for ci, low in zip(c[1:-1], bound[1:-1])]
              + [(2, sharp, sharp, "proven_full_recovery_for_c_at_least_2"),
                 (2.4, sharp, sharp, "proven_full_recovery_for_c_at_least_2")])

    monomial_specs = [
        (30,  [10, 11, 12, 13, 14, 15, 17, 19, 22, 25, 29, 32], WEAK,      "s"),
        (80,  [27, 30, 33, 36, 40, 44, 50, 58, 68, 78, 86],     "#734687", "o"),
        (240, [82, 92, 100, 108, 118, 132, 150, 174, 204, 234, 260], "#C0392B", "^"),
    ]
    mono_rows = []
    max_mono_radius = 0.0
    max_mono_quad = 0.0
    fig, ax = plt.subplots(figsize=(3.4, 2.55), layout="constrained")
    ax.fill_between(c, bound, sharp, color="#DCE6EC", zorder=1)
    ax.plot([1, 2], [sharp, sharp], color=VACUUM, lw=1.0, ls="--", zorder=2)
    ax.plot([1, 1], [0, sharp], color="#788692", lw=0.95, ls=":", zorder=2)
    ax.plot([0, 1], [0, 0], color=LOCAL, lw=2.0, zorder=3)
    ax.plot(c, bound, color=FRINGE, lw=1.75, zorder=3)
    ax.plot([2, 2.42], [sharp, sharp], color=LOCAL, lw=2.0, zorder=3)

    for U, ks, col, mk in monomial_specs:
        cs, rs = [], []
        for k in ks:
            row = evaluate_centered_monomial(U, k)
            mono_rows.append(row)
            max_mono_radius = max(max_mono_radius, row["ratio_enclosure_radius"])
            max_mono_quad = max(max_mono_quad, row["lemma_s1_quad_margin_over_D"])
            cs.append(row["c_actual"])
            rs.append(row["ratio"])
        ax.plot(cs, rs, color=col, lw=0.95, ls="-", marker=mk, ms=2.8, alpha=0.92,
                zorder=4, label=rf"$U={U}$")

    write_csv(
        data / "fig3_finite_monomials.csv",
        ("U", "M", "k", "centering_bound", "defect_decimal", "log_defect",
         "log_defect_lo", "log_defect_hi", "c_actual", "c_lo", "c_hi",
         "ratio", "ratio_lo", "ratio_hi", "lemma_s1_quad_margin_over_D", "ratio_enclosure_radius"),
        [[r[k0] for k0 in ("U", "M", "k", "centering_bound", "defect_decimal", "log_defect",
                           "log_defect_lo", "log_defect_hi", "c_actual", "c_lo", "c_hi",
                           "ratio", "ratio_lo", "ratio_hi", "lemma_s1_quad_margin_over_D",
                           "ratio_enclosure_radius")] for r in mono_rows],
    )

    ax.scatter([1], [0], s=22, facecolor="white", edgecolor=VACUUM, lw=1.0, zorder=5)
    ax.scatter([2], [sharp], s=19, facecolor=LOCAL, edgecolor=LOCAL, zorder=5)
    ax.text(0.45, 0.075, "Proven zero", color=LOCAL, ha="center", va="center", fontsize=8.0)
    ax.text(0.95, 0.38, "$c=1$\nopen", ha="right", va="center", color=VACUUM, fontsize=7.8)
    ax.annotate("Optimum\nundetermined", xy=(1.14, 0.565), xytext=(0.50, 0.57), color=VACUUM,
                ha="center", va="center", fontsize=7.8,
                arrowprops={"arrowstyle": "-", "lw": 0.75, "color": VACUUM})
    ax.annotate("Construction\nlower bound", xy=(1.40, np.interp(1.4, c, bound)),
                xytext=(1.73, 0.34), color=FRINGE, ha="center", va="center", fontsize=7.8,
                arrowprops={"arrowstyle": "-", "lw": 0.75, "color": FRINGE})
    ax.text(2.20, 0.52, "Full\nrecovery", color=LOCAL, ha="center", va="center", fontsize=7.8)
    ax.legend(title=r"Monomials ($M=2k$)", title_fontsize=7.1, fontsize=7.1,
              loc="lower right", handlelength=1.35, labelspacing=0.18, borderaxespad=0.25)
    ax.set(xlim=(0, 2.42), ylim=(-0.035, 0.735), xlabel=r"$c=M/\ln(1/\delta)$",
           ylabel=r"Efficiency $\mathcal{N}/\mathcal{D}$")
    ax.set_title("Centered-cutoff regimes & finite monomials", fontsize=8.3, weight="bold", loc="left", pad=4)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_yticks([0, 0.2, 0.4, sharp], ["0", "0.2", "0.4", r"$2/\pi$"])
    save(fig, out, 3)
    return {"formula_domain": "1<c<2", "zero_domain": "0<=c<1", "open_endpoint": 1,
            "full_recovery_domain": "c>=2", "curve_samples_including_limit_values": len(c),
            "finite_monomial_points": len(mono_rows),
            "largest_monomial_ratio_enclosure_radius": max_mono_radius,
            "largest_monomial_lemma_s1_margin_over_D": max_mono_quad}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=HERE.parent.parent / "figures")
    parser.add_argument("--data-dir", type=Path, default=HERE / "data")
    parser.add_argument("--bins", type=int, default=262144, help="Even number of Gaussian quantile bins")
    args = parser.parse_args()
    if args.bins < 1024 or args.bins % 2:
        parser.error("--bins must be even and at least 1024")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    args.data_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                         "font.size": 8.4, "axes.labelsize": 8.8, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.linewidth": 0.75,
                         "xtick.major.size": 3, "ytick.major.size": 3, "xtick.major.width": 0.75,
                         "ytick.major.width": 0.75, "xtick.labelsize": 8.4, "ytick.labelsize": 8.4,
                         "legend.frameon": False, "legend.fontsize": 8.3,
                         "pdf.fonttype": 42, "pdf.compression": 9})
    report = {"fig1": plot_mechanism(args.out_dir, args.data_dir),
              "fig2": plot_crossover(args.out_dir, args.data_dir, args.bins),
              "fig3": plot_cutoff(args.out_dir, args.data_dir),
              "versions": {"matplotlib": matplotlib.__version__, "numpy": np.__version__,
                           "scipy": scipy.__version__}}
    summary = json.dumps(report, indent=2)
    (args.data_dir / "parameters_and_errors.json").write_text(summary+"\n", encoding="utf-8")
    print(summary)


if __name__ == "__main__":
    main()
