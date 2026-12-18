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
from scipy.integrate import quad
from scipy.special import betaln, ellipe, ndtri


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
    fig, axes = plt.subplots(3, 1, figsize=(3.4, 4.65), layout="constrained")

    x = np.linspace(-3, 3, 601)
    vac = np.exp(-x**2 / 2)
    # The exact Fock Wigner polynomial for (|0>-eps|2>)/sqrt(1+eps^2).
    fock_polynomial = 1 - np.sqrt(2) * epsilon * x**2 + epsilon**2 * (1 - 2*x**2 + x**4/2)
    local = vac * fock_polynomial / (1 + epsilon**2)
    write_csv(data / "fig1_local.csv", ("X", "2pi_W_vac", "2pi_W_local"), zip(x, vac, local))
    ax = axes[0]
    panel(ax, "a", "Fixed Fock perturbation")
    ax.plot(x, vac, "--", color=VACUUM, lw=1.35, label=r"$|0\rangle$")
    ax.plot(x, local, color=LOCAL, lw=1.35, label=r"$\propto |0\rangle-\epsilon |2\rangle$")
    ax.set(xlabel=r"$X$ at $Y=0$", ylabel=r"$2\pi W$", ylim=(-0.035, 1.08))
    ax.set_yticks([0, 0.5, 1])
    ax.legend(loc="upper right", handlelength=1.65, labelspacing=0.25)

    x = np.linspace(-2.8, 2*a+2.8, 801)
    mass = 1 + t*t + 2*t*np.exp(-a*a/2)
    vacuum, cross, weak = (np.exp(-(x-center)**2/2) for center in (0, a, 2*a))
    write_csv(data / "fig1_envelopes.csv",
              ("X", "vacuum_own_peak", "cross_own_peak", "weak_packet_own_peak",
               "2pi_W_vacuum", "2pi_W_cross_envelope", "2pi_W_weak_packet"),
              zip(x, vacuum, cross, weak, vacuum/mass, 2*t*cross/mass, t*t*weak/mass))
    ax = axes[1]
    panel(ax, "b", "Separated packets (schematic)")
    ax.plot(x, vacuum, color=VACUUM, lw=1.4)
    ax.plot(x, cross, "--", color=FRINGE, lw=1.4)
    ax.plot(x, weak, ":", color=WEAK, lw=1.75)
    for center, label, color in ((0, "Vacuum", VACUUM), (a, "Interference", FRINGE),
                                 (2*a, "Weak packet", WEAK)):
        ax.text(center, 1.05, label, color=color, ha="center", va="bottom")
    ax.set(xlabel=r"$X$ at $Y=0$", ylabel="Envelope / peak (schematic)", ylim=(-0.035, 1.28))
    ax.set_xticks([0, a, 2*a], ["0", "$a$", "$2a$"])
    ax.set_yticks([0, 0.5, 1])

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
    ax.plot(y, scaled, color=FRINGE, lw=1.35)
    ax.fill_between(y, 0, scaled, where=scaled < 0, color=FRINGE, alpha=0.23, interpolate=True)
    ax.set(xlabel=r"$Y$ at $X=a$", ylabel=r"$W/W_{\rm int}^{\rm peak}$", ylim=(-0.98, 1.13))
    ax.set_yticks([-0.5, 0, 0.5, 1])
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
    fig, ax = plt.subplots(figsize=(3.4, 2.68), layout="constrained")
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
    ax.legend(loc="upper right", ncols=2, handlelength=1.55, columnspacing=1)
    save(fig, out, 2)
    return {"L_values": LOG_WEIGHTS, "lambda_min": float(LAMBDA_GRID[0]),
            "lambda_max": float(LAMBDA_GRID[-1]), "points_per_curve": len(LAMBDA_GRID),
            "quantile_bins": bins, "rounding_margin_per_expectation": ROUNDING_MARGIN,
            "largest_ratio_enclosure_radius": max_halfwidth,
            "largest_lambda_enclosure_radius": max_lambda_halfwidth,
            "largest_half_grid_ratio_change": max_coarse_diff,
            "largest_adaptive_ratio_change_at_checked_points": max_quad_diff,
            "largest_relative_wrapped_gaussian_density_error": max_phase}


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
    fig, ax = plt.subplots(figsize=(3.4, 2.62), layout="constrained")
    ax.fill_between(c, bound, sharp, color="#DCE6EC", zorder=1)
    ax.plot([1, 2], [sharp, sharp], color=VACUUM, lw=1, ls="--", zorder=2)
    ax.plot([1, 1], [0, sharp], color="#788692", lw=1, ls=":", zorder=2)
    ax.plot([0, 1], [0, 0], color=LOCAL, lw=2.0, zorder=3)
    ax.plot(c, bound, color=FRINGE, lw=1.65, zorder=3)
    ax.plot([2, 2.42], [sharp, sharp], color=LOCAL, lw=2.0, zorder=3)
    ax.scatter([1], [0], s=22, facecolor="white", edgecolor=VACUUM, lw=1.0, zorder=4)
    ax.scatter([2], [sharp], s=19, facecolor=LOCAL, edgecolor=LOCAL, zorder=4)
    ax.text(0.48, 0.070, "Proven zero", color=LOCAL, ha="center", va="center")
    ax.text(0.96, 0.40, "$c=1$ open", ha="right", va="center", color=VACUUM)
    ax.annotate("Optimum\nundetermined", xy=(1.14, 0.565), xytext=(0.61, 0.57), color=VACUUM,
                ha="center", va="center", arrowprops={"arrowstyle": "-", "lw": 0.8, "color": VACUUM})
    ax.annotate("Construction\nlower bound", xy=(1.40, np.interp(1.4, c, bound)),
                xytext=(1.52, 0.29), color=FRINGE, ha="center", va="center",
                arrowprops={"arrowstyle": "-", "lw": 0.8, "color": FRINGE})
    ax.text(2.19, 0.56, "Full\nrecovery", color=LOCAL, ha="center", va="center")
    ax.set(xlim=(0, 2.42), ylim=(-0.035, 0.735), xlabel=r"$c=M/\ln(1/\delta)$ (limiting value)",
           ylabel=r"Asymptotic efficiency $\mathcal{N}/\mathcal{D}$")
    ax.set_title("Centered-cutoff regimes (schematic)", fontsize=8.4, weight="bold", loc="left", pad=4)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_yticks([0, 0.2, 0.4, sharp], ["0", "0.2", "0.4", r"$2/\pi$"])
    save(fig, out, 3)
    return {"formula_domain": "1<c<2", "zero_domain": "0<=c<1", "open_endpoint": 1,
            "full_recovery_domain": "c>=2", "curve_samples_including_limit_values": len(c)}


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
