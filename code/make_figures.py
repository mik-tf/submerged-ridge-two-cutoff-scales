"""Generate publication figures for submerged-ridge-two-cutoff-scales."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "results" / "ridge_data.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(data):
    q1_rows = data["q1_shooting"]
    L_q1 = np.array([r["L"] for r in q1_rows], dtype=float)
    lb = np.array([r["q1_lb_over_b"] for r in q1_rows], dtype=float)
    q1b = np.array([r["q1_over_b"] for r in q1_rows], dtype=float)
    ub = np.array([r["q1_ub_over_b"] for r in q1_rows], dtype=float)

    # Panel B data: cutoffs q_0..q_5 vs L from b=2 (L=-log 2) to L=16
    # Use moderate_b_gap + paired_cutoffs + q1_shooting to show smooth curves
    # Wait: compute clean L grid from 0.5 to 16 using exact values from data
    # Interpolate from dense FV values stored or compute light FV here?
    # Keep make_figures.py fast and self-contained using saved data + analytic envelopes!
    pair_rows = data["paired_cutoffs"]
    mod_rows = data["moderate_b_gap"]

    # Build sorted points by L = -log(b)
    pts = []
    for r in mod_rows:
        L = -np.log(r["b"])
        pts.append((L, r["q1"], r["q2"], r["q3"]))
    # Add L=2,4 from q1_shooting for q1, and pair_rows for L=8,12,16
    L_pairs = np.array([r["L"] for r in pair_rows], dtype=float)
    q2_p = np.array([r["q2"] for r in pair_rows], dtype=float)
    q3_p = np.array([r["q3"] for r in pair_rows], dtype=float)
    q4_p = np.array([r["q4"] for r in pair_rows], dtype=float)
    q5_p = np.array([r["q5"] for r in pair_rows], dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Left: q1(b)/b vs L
    ax1.fill_between(L_q1, lb, ub, color="#4c78a8", alpha=0.18, label=r"Analytic bracket $[1/(b I_{\mathrm{CS}}),\, q_1^{\mathrm{ub}}/b]$")
    ax1.plot(L_q1, lb, "--", color="#2b5c8f", lw=1.3, label=r"Cauchy--Schwarz lower bound")
    ax1.plot(L_q1, ub, ":", color="#1f4e78", lw=1.4, label=r"$\arctan(t/b)$ upper bound")
    ax1.plot(L_q1, q1b, "o-", color="#d62728", lw=2.0, ms=5.5, label=r"High-precision $q_1(b)/b$")
    ax1.axhline(2.0 / np.pi, color="#222222", ls="-.", lw=1.2, label=r"Limit $2/\pi \approx 0.63662$")
    ax1.set_xlabel(r"$L = \log(1/b)$")
    ax1.set_ylabel(r"$q_1(b)/b$")
    ax1.set_title(r"(a) First cutoff scale $q_1(b) \sim 2b/\pi$")
    ax1.set_xlim(1.5, 16.5)
    ax1.set_ylim(0.60, 0.94)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Right: separation of scales from L=1 to L=16
    c_rows = data["panel_b_curve"]
    Lc = np.array([r["L"] for r in c_rows])
    q1c = np.array([r["q1"] for r in c_rows])
    q2c = np.array([r["q2"] for r in c_rows])
    q3c = np.array([r["q3"] for r in c_rows])
    q4c = np.array([r["q4"] for r in c_rows])
    q5c = np.array([r["q5"] for r in c_rows])

    ax2.plot(Lc, q1c, "o-", color="#d62728", lw=2.0, ms=4.5, label=r"$q_1(b)$ (odd, $\sim 2e^{-L}/\pi$)")
    ax2.plot(Lc, q2c, "s-", color="#1f77b4", lw=1.9, ms=4.5, label=r"$q_2(b)$ (even, $> 1/4$)")
    ax2.plot(Lc, q3c, "^--", color="#2ca02c", lw=1.6, ms=4.8, label=r"$q_3(b)$ (odd, $j=1$ partner)")
    ax2.plot(Lc, q4c, "D-", color="#9467bd", lw=1.6, ms=4.2, label=r"$q_4(b)$ (even, $j=2$)")
    ax2.plot(Lc, q5c, "v--", color="#8c564b", lw=1.5, ms=4.5, label=r"$q_5(b)$ (odd, $j=2$ partner)")
    ax2.axhline(0.25, color="#111111", ls="-.", lw=1.3, label=r"Universal gap threshold $q = 1/4$")
    ax2.set_xlabel(r"$L = \log(1/b)$")
    ax2.set_ylabel(r"Cutoff eigenvalue $q_n(b)$")
    ax2.set_title(r"(b) Two-scale spectral split across $q = 1/4$")
    ax2.set_xlim(0.8, 16.5)
    ax2.set_ylim(-0.04, 1.85)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, ncol=1, fontsize=8.0)

    fig.tight_layout(pad=1.2)
    fig.savefig(FIG_DIR / "fig1_two_scales.png", dpi=300)
    fig.savefig(FIG_DIR / "fig1_two_scales.pdf")
    plt.close(fig)


def make_fig2(data):
    pair_rows = data["paired_cutoffs"]
    L = np.array([r["L"] for r in pair_rows], dtype=float)
    sq2 = np.array([r["scaled_q2"] for r in pair_rows], dtype=float)
    sq3 = np.array([r["scaled_q3"] for r in pair_rows], dtype=float)
    sq4 = np.array([r["scaled_q4"] for r in pair_rows], dtype=float)
    sq5 = np.array([r["scaled_q5"] for r in pair_rows], dtype=float)

    L_dense = np.linspace(8.0, 128.0, 400)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    for ax, j, ev, od, c_ev, c_od, title in [
        (ax1, 1, sq2, sq3, "#1f77b4", "#2ca02c", r"(a) First pair ($j=1$): $q_2, q_3 \to 1/4 + (\pi/L)^2$"),
        (ax2, 2, sq4, sq5, "#9467bd", "#d62728", r"(b) Second pair ($j=2$): $q_4, q_5 \to 1/4 + (2\pi/L)^2$"),
    ]:
        sum_sq = sum(n * n for n in range(1, j + 1))
        lb = (j * L_dense / (L_dense + 6.0)) ** 2
        ub = (j * L_dense / (L_dense - 5.0)) ** 2 + (13.0 * sum_sq * L_dense**2) / (8.0 * (L_dense - 5.0) ** 3)
        ax.fill_between(L_dense, lb, ub, color="#7f7f7f", alpha=0.16, label="Explicit finite-$b$ theorem band")
        ax.plot(L_dense, lb, ":", color="#444444", lw=1.2, label="Lower bound $(jL/(L+6))^2$")
        ax.plot(L_dense, ub, "--", color="#444444", lw=1.2, label="Upper bound ($L>5$)")
        ax.plot(L, ev, "o-", color=c_ev, lw=1.9, ms=5.0, label=rf"Even $q_{{{2*j}}}$")
        ax.plot(L, od, "s--", color=c_od, lw=1.8, ms=4.8, label=rf"Odd $q_{{{2*j+1}}}$")
        ax.axhline(float(j * j), color="#111111", ls="-.", lw=1.2, label=rf"Limit $j^2 = {j*j}$")
        ax.set_xscale("log")
        ax.set_xticks(L)
        ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
        ax.set_xlabel(r"$L = \log(1/b)$")
        ax.set_ylabel(r"Rescaled excess $L^2(q_n - 1/4)/\pi^2$")
        ax.set_title(title)
        ax.grid(True, alpha=0.25)
        ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.0)

    ax1.set_ylim(0.15, 3.1)
    ax2.set_ylim(0.60, 14.5)

    fig.tight_layout(pad=1.2)
    fig.savefig(FIG_DIR / "fig2_paired_collapse.png", dpi=300)
    fig.savefig(FIG_DIR / "fig2_paired_collapse.pdf")
    plt.close(fig)


def make_fig3(data):
    pair_rows = data["paired_cutoffs"]
    # Plot N(k) across L for three regimes:
    # 1. Subcritical k = 0.40 <= 1/2 -> N(k) = 2
    # 2. Critical window k^2 = 1/4 + (2.5*pi/L)^2 -> N(k) = 2 + 2*floor(2.5) = 6
    # 3. Supercritical k = 0.70 > 1/2 -> N(k) grows linearly with L
    L_vals = np.array([r["L"] for r in pair_rows], dtype=float)
    # Also compute exact count from paired bounds / asymptotic formula and verify on L=8..128
    # For clean exact counts at L=8..128 using pair_rows + exact Weyl/sine count:
    # Actually at L in {8, 12, 16, 24, 32, 64, 128}, we have q2,q3,q4,q5 in pair_rows;
    # let's show the exact phase diagram in (k^2, L) or physical x-ODE N(k) at b=0.05, 0.2!
    idx_rows = data["index_match"]
    b05 = [r for r in idx_rows if abs(r["b"] - 0.05) < 1e-6]
    b20 = [r for r in idx_rows if abs(r["b"] - 0.20) < 1e-6]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Left: Physical x-ODE N_phys(k) vs cutoff count N_q(k) at b=0.05 and b=0.20
    ks_05 = np.array([r["k"] for r in b05])
    np_05 = np.array([r["N_phys"] for r in b05])
    nq_05 = np.array([r["N_q"] for r in b05])
    ks_20 = np.array([r["k"] for r in b20])
    np_20 = np.array([r["N_phys"] for r in b20])
    nq_20 = np.array([r["N_q"] for r in b20])

    ax1.plot(ks_05, np_05, "o-", color="#d62728", lw=1.8, ms=6.5, label=r"$N_{\mathrm{phys}}(k)$, $b=0.05$")
    ax1.plot(ks_05, nq_05, "x", color="#111111", ms=7.0, mew=1.6, label=r"$N_q(k)$, $b=0.05$")
    ax1.plot(ks_20, np_20, "s--", color="#1f77b4", lw=1.8, ms=5.5, label=r"$N_{\mathrm{phys}}(k)$, $b=0.20$")
    ax1.plot(ks_20, nq_20, "+", color="#111111", ms=8.0, mew=1.6, label=r"$N_q(k)$, $b=0.20$")
    ax1.axvline(0.5, color="#444444", ls="-.", lw=1.2, label=r"Gap threshold $k = 1/2$")
    ax1.set_xlabel(r"Along-ridge wavenumber $k$")
    ax1.set_ylabel(r"Trapped-mode count $N(k)$")
    ax1.set_title(r"(a) Truncated-domain $N_{\mathrm{phys}}(k) = N_q(k)$")
    ax1.set_xlim(0.0, 2.1)
    ax1.set_ylim(0.5, 13.5)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.2)

    # Right: Regime phase boundaries k^2 = 1/4 + (j*pi/L)^2 in (L, k^2) plane
    L_grid = np.linspace(6.0, 40.0, 300)
    k2_q1 = 2.0 * np.exp(-L_grid) / np.pi
    ax2.plot(L_grid, k2_q1, "-", color="#d62728", lw=1.8, label=r"$q_1(b) \approx \frac{2}{\pi}e^{-L}$ ($N: 1 \to 2$)")
    ax2.axhline(0.25, color="#111111", ls="-.", lw=1.4, label=r"Gap ceiling $k^2 = 1/4$ ($N=2$ on $q_1 < k^2 \leq 1/4$)")
    colors_j = ["#1f77b4", "#2ca02c", "#9467bd"]
    for j, col in zip([1, 2, 3], colors_j):
        L_min_lb = max(6.0, 2.0 * j * np.pi - 6.0)
        mask = L_grid >= L_min_lb
        Lg = L_grid[mask]
        k2_lo = 0.25 + (j * np.pi / (Lg + 6.0)) ** 2
        k2_hi = 0.25 + (j * np.pi / (Lg - 5.0)) ** 2 + (13.0 * np.pi**2 * sum(n * n for n in range(1, j + 1))) / (8.0 * (Lg - 5.0) ** 3)
        k2_asymp = 0.25 + (j * np.pi / L_grid) ** 2
        ax2.fill_between(Lg, k2_lo, np.minimum(k2_hi, 1.45), color=col, alpha=0.14)
        ax2.plot(L_grid, k2_asymp, "--", color=col, lw=1.6, label=rf"Pair $j={j}$: $1/4 + ({j}\pi/L)^2$")
    ax2.text(28.0, 0.14, r"$N(k) = 2$ ($q_1 < k^2 \leq 1/4$)", fontsize=9.5, ha="center", color="#222222")
    ax2.text(15.0, 0.032, r"$N(k) = 1$ ($0 < k^2 \leq q_1$)", fontsize=8.5, ha="center", color="#a01a1a")
    ax2.set_xlabel(r"$L = \log(1/b)$")
    ax2.set_ylabel(r"Squared wavenumber $k^2$")
    ax2.set_title(r"(b) Eventual trapped-mode count regimes")
    ax2.set_xlim(6.0, 40.0)
    ax2.set_ylim(0.0, 1.20)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.0)

    fig.tight_layout(pad=1.2)
    fig.savefig(FIG_DIR / "fig3_mode_regimes.png", dpi=300)
    fig.savefig(FIG_DIR / "fig3_mode_regimes.pdf")
    plt.close(fig)


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    make_fig1(data)
    make_fig2(data)
    make_fig3(data)
    print("Generated fig1_two_scales, fig2_paired_collapse, fig3_mode_regimes (png + pdf)")


if __name__ == "__main__":
    main()
