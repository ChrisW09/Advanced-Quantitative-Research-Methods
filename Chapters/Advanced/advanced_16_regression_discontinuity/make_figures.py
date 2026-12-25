"""Generate the matplotlib figures for the Advanced Module A16 deck
(Regression Discontinuity).

All figures are computed from clearly labelled simulations seeded with
np.random.default_rng(2024) and neighbouring seeds (one named generator per
simulation), or from a published formula (Maimonides' rule); nothing is sketched
by hand. The script also prints every number that the deck quotes. Run from
anywhere:

    python "Advanced/advanced_16_regression_discontinuity/make_figures.py"

Output: Advanced/advanced_16_regression_discontinuity/images/cha16_*.png at
200 dpi, in the figure style of the econometrics track.
"""

import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import binomtest

# The macOS Accelerate BLAS emits spurious "encountered in matmul" warnings.
warnings.filterwarnings("ignore", message=".*encountered in matmul", category=RuntimeWarning)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = ROOT / "ALL CSV FILES - 2nd Edition"   # not used here: the module is simulated
OUT = HERE / "images"
OUT.mkdir(parents=True, exist_ok=True)

ACCENT = "#26468C"   # treated / the method of the module
ORANGE = "#C8641E"   # naive or biased estimate, highlighted effect
GREY = "#7A7A7A"     # control group, background
GREEN = "#2E7D5B"    # the truth built into a simulation (dashed line)
RED = "#C62828"      # warnings only, always with a text label
LIGHT = "#9FB1DA"    # counterfactual, secondary series

plt.rcParams.update({
    "figure.dpi": 200, "savefig.dpi": 200,
    "font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12,
    "xtick.labelsize": 11, "ytick.labelsize": 11, "legend.fontsize": 11,
    "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "lines.linewidth": 2.2, "legend.frameon": False,
})

CUT = 60.0      # the scholarship is awarded at a test score of 60
TAU = 3.0       # true effect at the cutoff (thousand euros of earnings)
H0 = 8.0        # the bandwidth used as the default on the slides


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# ------------------------------------------------------------------
# The module's running simulation: a merit scholarship awarded at 60 points.
# Outcome: earnings at age 30 in thousand euros. True effect at the cutoff: 3.0.
# The effect grows with the score (3 + 0.08 * distance), so it is "local".
# ------------------------------------------------------------------
def m0(xc):
    """Mean earnings without the scholarship, as a function of score - 60."""
    return 32 + 6 * np.tanh(xc / 18)


def effect(xc):
    """Effect of the scholarship for a student with score 60 + xc."""
    return TAU + 0.08 * xc


def simulate(rng, n=4000):
    score = 20 + 80 * rng.beta(4.2, 4.0, n)          # test score, 20 to 100
    xc = score - CUT                                  # distance to the cutoff
    e_parent = rng.normal(0, 6, n)
    e_earn = rng.normal(0, 3.5, n)
    drive = rng.normal(0, 1, n)                       # motivation, not observed
    parent = 40 + 0.3 * xc + 5 * drive + e_parent     # parental income (pre-treatment)
    award = (score >= CUT).astype(int)                # the sharp rule
    earn0 = m0(xc) + 2 * drive + e_earn               # earnings without the scholarship
    earn = earn0 + effect(xc) * award
    return pd.DataFrame(dict(score=score, xc=xc, award=award, parent=parent,
                             earn=earn, earn0=earn0, drive=drive))


DF = simulate(np.random.default_rng(2024))
N = len(DF)
naive = DF.earn[DF.award == 1].mean() - DF.earn[DF.award == 0].mean()
print(f"[data] n = {N}, students with award = {DF.award.sum()}, share with award = "
      f"{DF.award.mean():.3f}, mean score = {DF.score.mean():.1f}")
print(f"[data] naive difference in mean earnings (award vs no award) = {naive:.2f} "
      f"(true effect at the cutoff {TAU:.1f})")
print(f"[data] mean earnings: with award = {DF.earn[DF.award == 1].mean():.2f}, "
      f"without = {DF.earn[DF.award == 0].mean():.2f}; mean parental income = "
      f"{DF.parent.mean():.1f}")
print(f"[data] true mean earnings at the cutoff: without award = {m0(0):.1f}, "
      f"with award = {m0(0) + TAU:.1f}")
print(f"[data] true effect at score 80 = {effect(20):.1f}, at score 45 = {effect(-15):.1f}")


def rd_local(df, h, y="earn", x="score", c=CUT, kernel="triangular"):
    """Local linear RD estimate with kernel weights and HC1 errors (statsmodels)."""
    d = df[np.abs(df[x] - c) < h].copy()
    d["x0"] = d[x] - c
    d["above"] = (d["x0"] >= 0).astype(int)
    d["w"] = 1 - np.abs(d["x0"]) / h if kernel == "triangular" else 1.0
    m = smf.wls(f"{y} ~ above * x0", data=d, weights=d["w"]).fit(cov_type="HC1")
    return m.params["above"], m.bse["above"], len(d), m


def ll_fast(x0, y, h):
    """The same estimate in plain numpy (used inside the replication loop)."""
    keep = np.abs(x0) < h
    xs, ys = x0[keep], y[keep]
    w = 1 - np.abs(xs) / h
    a = (xs >= 0).astype(float)
    X = np.column_stack([np.ones_like(xs), a, xs, a * xs])
    WX = X * w[:, None]
    return np.linalg.solve(X.T @ WX, WX.T @ ys)[1]


def poly_fit(x0, y, order):
    """Global polynomial of a given order with separate coefficients on each side."""
    a = (x0 >= 0).astype(float)
    cols = [np.ones_like(x0), a]
    for k in range(1, order + 1):
        cols += [x0 ** k, a * x0 ** k]
    X = np.column_stack(cols)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta


def poly_curve(beta, grid, order, side):
    out = beta[0] + side * beta[1]
    for k in range(1, order + 1):
        out = out + beta[2 * k] * grid ** k + side * beta[2 * k + 1] * grid ** k
    return out


def binned(df, y="earn", x="score", width=2.0, lo=20.0, hi=100.0):
    """Means of y in bins of the running variable; 60 is always a bin edge."""
    edges = np.arange(lo, hi + width, width)
    mid = (edges[:-1] + edges[1:]) / 2
    idx = np.digitize(df[x].values, edges) - 1
    g = df.groupby(idx)[y].agg(["mean", "size"])
    g = g[(g.index >= 0) & (g.index < len(mid)) & (g["size"] >= 5)]
    return mid[g.index.values], g["mean"].values


EST, SE, NH, MOD = rd_local(DF, H0)
print(f"[sharp] local linear, triangular kernel, h = {H0:.0f}: estimate = {EST:.2f}, "
      f"SE = {SE:.2f}, 95% CI = [{EST - 1.96 * SE:.2f}, {EST + 1.96 * SE:.2f}], "
      f"n in window = {NH}")
print(f"[sharp] fitted lines at the cutoff: left intercept = {MOD.params['Intercept']:.2f}, "
      f"right intercept = {MOD.params['Intercept'] + MOD.params['above']:.2f}, "
      f"slope left = {MOD.params['x0']:.3f}, slope right = "
      f"{MOD.params['x0'] + MOD.params['above:x0']:.3f}")
est_u, se_u, n_u, _ = rd_local(DF, H0, kernel="uniform")
print(f"[sharp] same window, uniform kernel: estimate = {est_u:.2f}, SE = {se_u:.2f}")
assert abs(ll_fast(DF.xc.values, DF.earn.values, H0) - EST) < 1e-8

BWS = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40]
BW_ROWS = [(h,) + rd_local(DF, h)[:3] for h in BWS]
for h, b, s, nn in BW_ROWS:
    print(f"[bandwidth] h = {h:>2}: estimate = {b:.2f}, SE = {s:.2f}, n = {nn}")

# Numbers for the "In Python" slides and for the exercises
DF["mid"] = 2 * np.floor(DF.score / 2) + 1            # midpoint of a 2-point bin
_means = DF.groupby("mid").earn.mean()
print("[bins] mean earnings by bin midpoint: " +
      ", ".join(f"{int(k)}: {v:.2f}" for k, v in _means.loc[55:65].items()))
for h in [4, 8, 12, 16, 20]:
    b, s_, nn, _ = rd_local(DF, h)
    print(f"[exercise] h = {h:>2}: estimate = {b:.2f}, SE = {s_:.2f}, 95% CI = "
          f"[{b - 1.96 * s_:.2f}, {b + 1.96 * s_:.2f}], n = {nn}")
for kern in ["uniform", "triangular"]:
    b, s_, nn, _ = rd_local(DF, 5.0, kernel=kern)
    print(f"[exercise A16.3] h = 5, {kern} kernel: estimate = {b:.2f}, SE = {s_:.2f}, "
          f"n = {nn}")
# Kernel and bandwidth: the two kernels at four bandwidths (appendix table)
_kdiff = []
for h in [4, 5, 8, 20]:
    bu, su, nn, _ = rd_local(DF, float(h), kernel="uniform")
    bt, st, _, _ = rd_local(DF, float(h), kernel="triangular")
    _kdiff.append(abs(round(bu, 2) - round(bt, 2)))
    print(f"[kernel] h = {h:>2}: uniform = {bu:.2f} (SE {su:.2f}), triangular = {bt:.2f} "
          f"(SE {st:.2f}), difference = {bu - bt:+.3f}, from the rounded values = "
          f"{_kdiff[-1]:.2f}, n = {nn}")
print(f"[kernel] the kernels differ by {min(_kdiff):.2f} to {max(_kdiff):.2f} at the same "
      f"bandwidth")
_d = DF[np.abs(DF.xc) < H0].copy()
_d["w"] = 1 - np.abs(_d.xc) / H0
_m = smf.wls("earn ~ award * xc + parent", data=_d, weights=_d["w"]).fit(cov_type="HC1")
print(f"[covadj] h = 8 with parental income as a control: estimate = "
      f"{_m.params['award']:.2f}, SE = {_m.bse['award']:.2f} (without: {EST:.2f}, {SE:.2f})")
print(f"[sharp] conf_int from statsmodels: "
      f"{[round(float(v), 2) for v in MOD.conf_int().loc['above']]}")

# Global fits on the same data
g_lin = smf.ols("earn ~ award * xc", DF).fit(cov_type="HC1")
print(f"[global] straight line on each side: estimate = {g_lin.params['award']:.2f}, "
      f"SE = {g_lin.bse['award']:.2f}")
GLOBAL = {}
for order in range(1, 7):
    terms = " + ".join(f"award*I(xc**{k})" for k in range(1, order + 1))
    g = smf.ols("earn ~ " + terms, DF).fit(cov_type="HC1")
    GLOBAL[order] = (g.params["award"], g.bse["award"])
    print(f"[global] polynomial of order {order}: estimate = {g.params['award']:.2f}, "
          f"SE = {g.bse['award']:.2f}")


def fig_rdplot():
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    ax.scatter(DF.score, DF.earn, s=5, color=GREY, alpha=0.13, linewidths=0)
    mid, mean = binned(DF)
    lo, hi = mid < CUT, mid >= CUT
    ax.scatter(mid[lo], mean[lo], s=34, color=GREY, zorder=3, label="no award")
    ax.scatter(mid[hi], mean[hi], s=34, color=ACCENT, zorder=3, label="award")
    for side, colour in [(DF.score < CUT, GREY), (DF.score >= CUT, ACCENT)]:
        d = DF[side]
        coef = np.polyfit(d.xc, d.earn, 3)
        grid = np.linspace(d.xc.min(), d.xc.max(), 200)
        ax.plot(grid + CUT, np.polyval(coef, grid), color=colour, lw=2.0, zorder=2)
    ax.axvline(CUT, color="k", lw=1, ls="--")
    left = MOD.params["Intercept"]
    ax.plot([CUT, CUT], [left, left + EST], color=ORANGE, lw=5, solid_capstyle="butt",
            zorder=4)
    ax.annotate("jump at 60", xy=(CUT + 0.4, left + EST / 2), xytext=(CUT + 5, 26.5),
                color=ORANGE, fontweight="bold", va="center",
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    ax.text(41, 23.4, "no award", color=GREY, ha="center")
    ax.text(84, 46.6, "award", color=ACCENT, ha="center")
    ax.set_xlim(24, 98)
    ax.set_ylim(20, 49)
    ax.set_xlabel("test score (cutoff at 60)")
    ax.set_ylabel("earnings at age 30\n(thousand euros)")
    ax.set_title("Dots: mean earnings in bins of 2 points")
    save(fig, "cha16_rdplot.png")


def fig_potential():
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    grid = np.linspace(-35, 37, 400)
    y0g, y1g = m0(grid), m0(grid) + effect(grid)
    below, above = grid < 0, grid >= 0
    ax.plot(grid[below] + CUT, y0g[below], color=GREY, lw=2.6)
    ax.plot(grid[above] + CUT, y0g[above], color=GREY, lw=2.0, ls="--")
    ax.plot(grid[above] + CUT, y1g[above], color=ACCENT, lw=2.6)
    ax.plot(grid[below] + CUT, y1g[below], color=LIGHT, lw=2.0, ls="--")
    ax.axvline(CUT, color="k", lw=1, ls="--")
    ax.plot([CUT, CUT], [m0(0), m0(0) + TAU], color=ORANGE, lw=5, solid_capstyle="butt",
            zorder=4)
    ax.annotate("effect at the cutoff\n" + r"$\tau$ = 3.0", xy=(CUT - 0.4, m0(0) + TAU / 2),
                xytext=(43, 41.0), color=ORANGE, fontweight="bold", ha="center", va="center",
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    ax.text(44, 24.3, "mean of $Y(0)$: observed", color=GREY, ha="center")
    ax.text(85, 33.3, "mean of $Y(0)$:\nnot observed", color=GREY, ha="center", va="center")
    ax.text(84, 46.3, "mean of $Y(1)$: observed", color=ACCENT, ha="center")
    ax.text(35.5, 31.6, "mean of $Y(1)$:\nnot observed", color=LIGHT, ha="center", va="center")
    ax.set_xlim(24, 98)
    ax.set_ylim(23, 48.5)
    ax.set_xlabel("test score (cutoff at 60)")
    ax.set_ylabel("mean earnings\n(thousand euros)")
    ax.set_title("Each curve is observed on one side of the cutoff only")
    save(fig, "cha16_potential.png")


def fig_three_fits():
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3), sharey=True)
    mid, mean = binned(DF)
    x0, y = DF.xc.values, DF.earn.values
    gl, gr = np.linspace(-35, 0, 200), np.linspace(0, 37, 200)
    specs = [("Straight line on each side", 1), ("Polynomial of order 5", 5)]
    for ax, (title, order) in zip(axes[:2], specs):
        beta = poly_fit(x0, y, order)
        ax.plot(gl + CUT, poly_curve(beta, gl, order, 0), color=ORANGE, lw=2.2)
        ax.plot(gr + CUT, poly_curve(beta, gr, order, 1), color=ORANGE, lw=2.2)
        ax.set_title(f"{title}\nestimate {GLOBAL[order][0]:.2f} (SE {GLOBAL[order][1]:.2f})",
                     fontsize=11.5)
    ax = axes[2]
    p = MOD.params
    wl, wr = np.linspace(-H0, 0, 50), np.linspace(0, H0, 50)
    ax.axvspan(CUT - H0, CUT + H0, color=ACCENT, alpha=0.08, lw=0)
    ax.plot(wl + CUT, p["Intercept"] + p["x0"] * wl, color=ACCENT, lw=2.4)
    ax.plot(wr + CUT, p["Intercept"] + p["above"] + (p["x0"] + p["above:x0"]) * wr,
            color=ACCENT, lw=2.4)
    ax.set_title(f"Lines within {H0:.0f} points of 60\nestimate {EST:.2f} (SE {SE:.2f})",
                 fontsize=11.5)
    for ax in axes:
        ax.scatter(mid, mean, s=16, color=GREY, zorder=3)
        ax.axvline(CUT, color="k", lw=1, ls="--")
        ax.set_xlim(24, 98)
        ax.set_ylim(22, 48)
        ax.set_xlabel("test score")
    axes[0].set_ylabel("earnings (thousand euros)")
    save(fig, "cha16_three_fits.png")


# ------------------------------------------------------------------
# A relation with a bend and NO jump: straight lines invent a jump.
# ------------------------------------------------------------------
RNG_NJ = np.random.default_rng(2028)
NJ_SCORE = 20 + 80 * RNG_NJ.beta(4.2, 4.0, N)
NJ_XC = NJ_SCORE - CUT
NJ_Y = 32 + 6 * np.tanh(NJ_XC / 8) + RNG_NJ.normal(0, 4, N)
NJ = pd.DataFrame(dict(score=NJ_SCORE, xc=NJ_XC, earn=NJ_Y,
                       award=(NJ_XC >= 0).astype(int)))
nj_lin = smf.ols("earn ~ award * xc", NJ).fit(cov_type="HC1")
nj_est, nj_se, _, nj_mod = rd_local(NJ, 5.0)
print(f"[nojump] true jump 0: straight lines give {nj_lin.params['award']:.2f} "
      f"(SE {nj_lin.bse['award']:.2f}); local linear with h = 5 gives {nj_est:.2f} "
      f"(SE {nj_se:.2f})")
print(f"[nojump] straight lines: estimate / SE = "
      f"{nj_lin.params['award'] / nj_lin.bse['award']:.1f} standard errors from zero")


def fig_nojump():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), sharey=True)
    mid, mean = binned(NJ)
    gl, gr = np.linspace(-35, 0, 100), np.linspace(0, 37, 100)
    b = nj_lin.params
    ax = axes[0]
    ax.plot(gl + CUT, b["Intercept"] + b["xc"] * gl, color=ORANGE)
    ax.plot(gr + CUT, b["Intercept"] + b["award"] + (b["xc"] + b["award:xc"]) * gr,
            color=ORANGE)
    ax.set_title(f"Straight lines: 'jump' of {b['award']:.1f}")
    ax = axes[1]
    p = nj_mod.params
    wl, wr = np.linspace(-5, 0, 50), np.linspace(0, 5, 50)
    ax.axvspan(CUT - 5, CUT + 5, color=ACCENT, alpha=0.08, lw=0)
    ax.plot(wl + CUT, p["Intercept"] + p["x0"] * wl, color=ACCENT, lw=2.4)
    ax.plot(wr + CUT, p["Intercept"] + p["above"] + (p["x0"] + p["above:x0"]) * wr,
            color=ACCENT, lw=2.4)
    ax.set_title(f"Lines within 5 points: jump of {nj_est:.1f}".replace("-", "\u2212"))
    for ax in axes:
        ax.scatter(mid, mean, s=18, color=GREY, zorder=3)
        ax.axvline(CUT, color="k", lw=1, ls="--")
        ax.set_xlim(24, 98)
        ax.set_xlabel("running variable (cutoff at 60)")
    axes[0].set_ylabel("outcome")
    save(fig, "cha16_nojump.png")


def fig_bandwidth():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    hs = np.array([r[0] for r in BW_ROWS], float)
    est = np.array([r[1] for r in BW_ROWS])
    se = np.array([r[2] for r in BW_ROWS])
    ax.axhline(TAU, color=GREEN, lw=1.8, ls="--")
    ax.text(40.6, TAU - 0.08, "truth 3.0", color=GREEN, va="top", ha="right")
    ax.errorbar(hs, est, yerr=1.96 * se, fmt="o", color=ACCENT, ms=6, capsize=3, lw=1.6)
    k = BWS.index(int(H0))
    ax.scatter([hs[k]], [est[k]], s=110, facecolors="none", edgecolors=ORANGE, lw=2.2, zorder=4)
    ax.text(3.1, 4.75, "small $h$: few observations,\nwide interval", color=ACCENT, va="top")
    ax.text(29.0, 2.15, "large $h$: narrow interval,\nbut the estimate drifts",
            color=ACCENT, va="top", ha="center")
    ax.set_xlabel("bandwidth $h$ (score points on each side of the cutoff)")
    ax.set_ylabel("estimated jump\nwith 95% interval")
    ax.set_xlim(0, 42)
    ax.set_ylim(-0.3, 5.0)
    ax.set_title("The same data, thirteen bandwidths")
    save(fig, "cha16_bandwidth.png")


# ------------------------------------------------------------------
# Replication study: 500 samples of the same design, several estimators.
# ------------------------------------------------------------------
REPS = 500
H_GRID = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40]
RNG_REP = np.random.default_rng(2027)
ll = np.zeros((REPS, len(H_GRID)))        # local linear, triangular kernel
lc = np.zeros((REPS, len(H_GRID)))        # difference in means inside the window
gp = np.zeros((REPS, 3))                  # global polynomials of order 1, 3, 5
for r in range(REPS):
    d = simulate(RNG_REP)
    x0, y = d.xc.values, d.earn.values
    for j, h in enumerate(H_GRID):
        ll[r, j] = ll_fast(x0, y, h)
        keep = np.abs(x0) < h
        lc[r, j] = y[keep & (x0 >= 0)].mean() - y[keep & (x0 < 0)].mean()
    for j, order in enumerate([1, 3, 5]):
        gp[r, j] = poly_fit(x0, y, order)[1]
LL_BIAS, LL_SD = ll.mean(0) - TAU, ll.std(0, ddof=1)
LL_MSE = LL_BIAS ** 2 + LL_SD ** 2
LC_BIAS = lc.mean(0) - TAU
for j, h in enumerate(H_GRID):
    print(f"[reps] local linear h = {h:>2}: mean = {ll[:, j].mean():.2f}, bias = "
          f"{LL_BIAS[j]:+.2f}, sd = {LL_SD[j]:.2f}, MSE = {LL_MSE[j]:.3f}, "
          f"RMSE = {np.sqrt(LL_MSE[j]):.2f} | "
          f"difference in means: mean = {lc[:, j].mean():.2f}, bias = {LC_BIAS[j]:+.2f}")
j_best = int(np.argmin(LL_MSE))
print(f"[reps] smallest MSE at h = {H_GRID[j_best]} (MSE {LL_MSE[j_best]:.3f}, "
      f"RMSE {np.sqrt(LL_MSE[j_best]):.2f})")
for j, order in enumerate([1, 3, 5]):
    b, s = gp[:, j].mean() - TAU, gp[:, j].std(ddof=1)
    print(f"[reps] global polynomial order {order}: mean = {gp[:, j].mean():.2f}, "
          f"bias = {b:+.2f}, sd = {s:.2f}, RMSE = {np.sqrt(b * b + s * s):.2f}")


def fig_mse():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    hs = np.array(H_GRID, float)
    ax.plot(hs, LL_SD ** 2, "-o", color=LIGHT, ms=5, label="variance")
    ax.plot(hs, LL_BIAS ** 2, "-o", color=ORANGE, ms=5, label="squared bias")
    ax.plot(hs, LL_MSE, "-o", color=ACCENT, ms=6, lw=2.6, label="mean squared error")
    ax.scatter([hs[j_best]], [LL_MSE[j_best]], s=130, facecolors="none",
               edgecolors=ACCENT, lw=2.0, zorder=4)
    ax.annotate(f"smallest error\nat h = {H_GRID[j_best]}",
                xy=(hs[j_best], LL_MSE[j_best]), xytext=(hs[j_best] - 4.5, 0.36),
                color=ACCENT, arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.4))
    ax.text(31.0, 0.085, "variance", color=LIGHT, va="bottom", fontweight="bold")
    ax.text(33.5, 0.50, "squared bias", color=ORANGE, va="top", ha="left", fontweight="bold")
    ax.text(27.0, 0.60, "mean squared error", color=ACCENT, va="bottom", ha="right",
            fontweight="bold")
    ax.set_xlabel("bandwidth $h$")
    ax.set_ylabel("error of the estimate\n(500 simulated samples)")
    ax.set_xlim(0, 42)
    ax.set_ylim(0, max(LL_MSE.max(), 0.7) * 1.05)
    ax.set_title("A small bandwidth is noisy, a large one is biased")
    save(fig, "cha16_mse.png")


def fig_kernel():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.4, 3.9), sharex=True,
                                   gridspec_kw=dict(height_ratios=[1, 2.3], hspace=0.12))
    grid = np.linspace(CUT - 14, CUT + 14, 400)
    w = np.clip(1 - np.abs(grid - CUT) / H0, 0, None)
    ax1.fill_between(grid, 0, w, color=ACCENT, alpha=0.25, lw=0)
    ax1.plot(grid, w, color=ACCENT)
    ax1.set_ylabel("weight")
    ax1.set_yticks([0, 1])
    ax1.set_ylim(0, 1.15)
    ax1.set_title(f"Triangular kernel with h = {H0:.0f}: observations near 60 count most")
    d = DF[np.abs(DF.xc) < 14]
    wd = np.clip(1 - np.abs(d.xc) / H0, 0, None).values
    colours = np.zeros((len(d), 4))
    colours[:] = matplotlib.colors.to_rgba(ACCENT)
    colours[:, 3] = 0.08 + 0.72 * wd
    out = wd == 0
    colours[out] = matplotlib.colors.to_rgba(GREY, 0.18)
    ax2.scatter(d.score, d.earn, s=9, c=colours, linewidths=0)
    p = MOD.params
    wl, wr = np.linspace(-H0, 0, 50), np.linspace(0, H0, 50)
    ax2.plot(wl + CUT, p["Intercept"] + p["x0"] * wl, color="k", lw=2.2)
    ax2.plot(wr + CUT, p["Intercept"] + p["above"] + (p["x0"] + p["above:x0"]) * wr,
             color="k", lw=2.2)
    for ax in (ax1, ax2):
        ax.axvline(CUT, color="k", lw=1, ls="--")
        ax.axvline(CUT - H0, color=GREY, lw=1, ls=":")
        ax.axvline(CUT + H0, color=GREY, lw=1, ls=":")
    ax1.text(CUT - 13.7, 0.55, "weight 0\noutside the\nwindow", color=GREY, ha="left",
             va="center", fontsize=10)
    ax2.set_ylim(20, 48)
    ax2.set_xlim(CUT - 14, CUT + 14)
    ax2.set_xlabel("test score")
    ax2.set_ylabel("earnings\n(thousand euros)")
    fig.savefig(OUT / "cha16_kernel.png", bbox_inches="tight")
    plt.close(fig)
    print("wrote cha16_kernel.png")


# ------------------------------------------------------------------
# Manipulation: some students just below 60 get their score raised.
# Those who manage this have more drive, which also raises earnings.
# ------------------------------------------------------------------
RNG_MAN = np.random.default_rng(2026)
MAN = DF.copy()
cand = (MAN.score >= 55) & (MAN.score < CUT) & (MAN.drive > 0.3)
moved = cand & (RNG_MAN.random(N) < 0.8)
MAN.loc[moved, "score"] = CUT + RNG_MAN.uniform(0, 2.5, int(moved.sum()))
MAN["award"] = (MAN.score >= CUT).astype(int)
# earnings still follow the true score (DF.xc); only the award changes
MAN["earn"] = DF.earn0 + effect(DF.xc) * MAN.award
man_est, man_se, _, _ = rd_local(MAN, H0)
man_cov, man_cov_se, _, _ = rd_local(MAN, H0, y="parent")
cov_est, cov_se, _, _ = rd_local(DF, H0, y="parent")


# Donut: drop the scores that could have been manipulated (55 to 62.5) and
# extrapolate the two lines across the gap, with a wider window.
_dn = MAN[(MAN.score < 55) | (MAN.score >= 62.5)]
dn_est, dn_se, dn_n, _ = rd_local(_dn, 15.0)
man15_est, man15_se, _, _ = rd_local(MAN, 15.0)
print(f"[donut] manipulated data, h = 15: all scores = {man15_est:.2f} (SE {man15_se:.2f}); "
      f"without scores from 55 to 62.5 = {dn_est:.2f} (SE {dn_se:.2f}), n = {dn_n}")


def counts(df, width=2.0):
    below = int(((df.score >= CUT - width) & (df.score < CUT)).sum())
    above = int(((df.score >= CUT) & (df.score < CUT + width)).sum())
    return below, above


c_ok, c_man = counts(DF), counts(MAN)
print(f"[density] honest scores: {c_ok[0]} students in [58, 60), {c_ok[1]} in [60, 62)")
print(f"[density] manipulated scores: {c_man[0]} in [58, 60), {c_man[1]} in [60, 62); "
      f"{int(moved.sum())} students were moved above the cutoff")
for _name, (_lo, _hi) in [("honest", c_ok), ("manipulated", c_man)]:
    print(f"[density] binomial test of {_lo} against {_hi} ({_name} scores): p = "
          f"{binomtest(int(_lo), int(_lo + _hi), 0.5).pvalue:.4g}")
print(f"[manip] RD estimate with manipulated scores = {man_est:.2f} (SE {man_se:.2f}), "
      f"truth {TAU:.1f}, honest estimate {EST:.2f}")
for h in [4, 8, 12, 20]:
    b, s_, nn, _ = rd_local(MAN, h)
    print(f"[extended A16.1] re-marked scores, h = {h:>2}: estimate = {b:.2f}, "
          f"SE = {s_:.2f}, n = {nn}")
print(f"[covariate] jump in parental income: honest = {cov_est:.2f} (SE {cov_se:.2f}), "
      f"manipulated = {man_cov:.2f} (SE {man_cov_se:.2f})")


def fig_density():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), sharey=True)
    edges = np.arange(40, 81, 1.0)
    for ax, d, title, c in [(axes[0], DF, "Honest scores", c_ok),
                            (axes[1], MAN, "Scores just below 60 were raised", c_man)]:
        h, _ = np.histogram(d.score, bins=edges)
        mid = (edges[:-1] + edges[1:]) / 2
        cols = [GREY if m < CUT else ACCENT for m in mid]
        if d is MAN:
            cols = [ORANGE if 55 <= m < 62.5 else col for m, col in zip(mid, cols)]
        ax.bar(mid, h, width=0.9, color=cols)
        ax.axvline(CUT, color="k", lw=1, ls="--")
        ax.set_title(title)
        ax.set_xlabel("test score (bins of 1 point)")
        ax.text(0.03, 0.95, f"58 to 60: {c[0]}\n60 to 62: {c[1]}", transform=ax.transAxes,
                va="top", fontsize=11)
    axes[0].set_ylabel("number of students")
    axes[0].set_ylim(0, 215)
    save(fig, "cha16_density.png")


# Placebo cutoffs: no rule changes there, so the estimate should be near zero.
PLACEBO = []
for c in [40, 45, 50, 60, 70, 75, 80]:
    if c < CUT:
        d = DF[DF.score < CUT]
    elif c > CUT:
        d = DF[DF.score >= CUT]
    else:
        d = DF
    b, s, nn, _ = rd_local(d, H0, c=c)
    PLACEBO.append((c, b, s))
    print(f"[placebo] cutoff {c}: estimate = {b:+.2f}, SE = {s:.2f}, t = {b / s:+.1f}, n = {nn}")


def fig_validity():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.3))
    ax = axes[0]
    mid, mean = binned(DF, y="parent")
    keep = (mid > 40) & (mid < 80)
    ax.scatter(mid[keep], mean[keep], s=24, color=GREY, zorder=3)
    _, _, _, mc = rd_local(DF, H0, y="parent")
    p = mc.params
    wl, wr = np.linspace(-H0, 0, 50), np.linspace(0, H0, 50)
    ax.plot(wl + CUT, p["Intercept"] + p["x0"] * wl, color=ACCENT, lw=2.4)
    ax.plot(wr + CUT, p["Intercept"] + p["above"] + (p["x0"] + p["above:x0"]) * wr,
            color=ACCENT, lw=2.4)
    ax.axvline(CUT, color="k", lw=1, ls="--")
    ax.set_xlim(40, 80)
    ax.set_xlabel("test score")
    ax.set_ylabel("parental income\n(thousand euros)")
    ax.set_title(f"A covariate: jump of {cov_est:.1f} (SE {cov_se:.1f})".replace("-", "\u2212"))
    ax = axes[1]
    cs = np.array([r[0] for r in PLACEBO], float)
    bs = np.array([r[1] for r in PLACEBO])
    ss = np.array([r[2] for r in PLACEBO])
    real = cs == CUT
    ax.axhline(0, color="k", lw=1)
    ax.errorbar(cs[~real], bs[~real], yerr=1.96 * ss[~real], fmt="o", color=GREY, ms=6,
                capsize=3, lw=1.6)
    ax.errorbar(cs[real], bs[real], yerr=1.96 * ss[real], fmt="o", color=ACCENT, ms=7,
                capsize=3, lw=2.0)
    ax.text(CUT + 1.5, bs[real][0] + 0.75, "the real\ncutoff", color=ACCENT, va="center")
    ax.set_xticks(cs)
    ax.set_xlabel("cutoff used in the estimation")
    ax.set_ylabel("estimated jump in earnings")
    ax.set_title("Placebo cutoffs")
    save(fig, "cha16_validity.png")


# ------------------------------------------------------------------
# Fuzzy design: reaching 60 points gives an OFFER. Some students below 60
# receive a scholarship through a hardship rule (20%), some above decline (25%).
# ------------------------------------------------------------------
RNG_FZ = np.random.default_rng(2025)
u = RNG_FZ.random(N)
FZ = DF[["score", "xc", "parent", "earn0"]].copy()
FZ["offer"] = (FZ.score >= CUT).astype(int)
FZ["always"] = (u < 0.20).astype(int)                 # scholarship with or without offer
FZ["never"] = (u > 0.75).astype(int)                  # no scholarship even with offer
FZ["schol"] = ((FZ.always == 1) | ((FZ.never == 0) & (FZ.offer == 1))).astype(int)
FZ["earn"] = FZ.earn0 + effect(FZ.xc) * FZ.schol
fs, fs_se, _, fs_mod = rd_local(FZ, H0, y="schol")
rf, rf_se, _, rf_mod = rd_local(FZ, H0, y="earn")
print(f"[fuzzy] scholarship rate just below = {fs_mod.params['Intercept']:.3f}, just above = "
      f"{fs_mod.params['Intercept'] + fs_mod.params['above']:.3f}")
print(f"[fuzzy] jump in the scholarship rate (first stage) = {fs:.3f} (SE {fs_se:.3f})")
print(f"[fuzzy] jump in earnings (reduced form) = {rf:.3f} (SE {rf_se:.2f})")
print(f"[fuzzy] shares in the whole sample: always-takers = {FZ.always.mean():.3f}, "
      f"never-takers = {FZ.never.mean():.3f}, compliers = "
      f"{1 - FZ.always.mean() - FZ.never.mean():.3f}")
print(f"[fuzzy] ratio = {rf / fs:.2f} (true effect at the cutoff {TAU:.1f}); "
      f"a sharp analysis that ignores take-up would report {rf:.2f}")
naive_fz = FZ.earn[FZ.schol == 1].mean() - FZ.earn[FZ.schol == 0].mean()
print(f"[fuzzy] naive difference in means, scholarship vs none = {naive_fz:.2f}")
# bootstrap standard error of the ratio (resample students, 500 draws)
RNG_BS = np.random.default_rng(2029)
bs_ratio = []
xf, yf, sf = FZ.xc.values, FZ.earn.values, FZ.schol.values.astype(float)
for _ in range(500):
    idx = RNG_BS.integers(0, N, N)
    bs_ratio.append(ll_fast(xf[idx], yf[idx], H0) / ll_fast(xf[idx], sf[idx], H0))
fz_se = float(np.std(bs_ratio, ddof=1))
print(f"[fuzzy] bootstrap SE of the ratio = {fz_se:.2f}")


def fig_fuzzy():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.3))
    wl, wr = np.linspace(-H0, 0, 50), np.linspace(0, H0, 50)
    for ax, ycol, mod, jump, title, unit in [
            (axes[0], "schol", fs_mod, fs, "Share with a scholarship", ""),
            (axes[1], "earn", rf_mod, rf, "Mean earnings (thousand euros)", "")]:
        mid, mean = binned(FZ, y=ycol)
        keep = (mid > 40) & (mid < 80)
        ax.scatter(mid[keep & (mid < CUT)], mean[keep & (mid < CUT)], s=24, color=GREY, zorder=3)
        ax.scatter(mid[keep & (mid >= CUT)], mean[keep & (mid >= CUT)], s=24, color=ACCENT,
                   zorder=3)
        p = mod.params
        ax.plot(wl + CUT, p["Intercept"] + p["x0"] * wl, color=GREY, lw=2.4)
        ax.plot(wr + CUT, p["Intercept"] + p["above"] + (p["x0"] + p["above:x0"]) * wr,
                color=ACCENT, lw=2.4)
        ax.axvline(CUT, color="k", lw=1, ls="--")
        ax.plot([CUT, CUT], [p["Intercept"], p["Intercept"] + p["above"]], color=ORANGE,
                lw=5, solid_capstyle="butt", zorder=4)
        ax.set_xlim(40, 80)
        ax.set_xlabel("test score")
        ax.set_title(title)
    axes[0].set_ylim(0, 1)
    axes[0].text(CUT + 1.3, 0.46, f"jump {fs:.2f}", color=ORANGE, fontweight="bold", va="center")
    axes[1].annotate(f"jump {rf:.2f}", xy=(CUT + 0.3, rf_mod.params["Intercept"] + rf / 2),
                     xytext=(CUT + 4.5, 30.3), color=ORANGE, fontweight="bold", va="center",
                     arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    save(fig, "cha16_fuzzy.png")


# ------------------------------------------------------------------
# Maimonides' rule (Angrist and Lavy 1999): classes are capped at 40 pupils.
# Predicted class size = enrolment / (int((enrolment - 1) / 40) + 1).
# ------------------------------------------------------------------
def maimonides(e):
    return e / (np.floor((e - 1) / 40) + 1)


for e in [40, 41, 80, 81, 120, 121]:
    print(f"[maimonides] enrolment {e}: predicted class size = {maimonides(e):.1f}")


def fig_maimonides():
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    e = np.arange(1, 201)
    size = maimonides(e)
    for lo in range(1, 201, 40):
        seg = (e >= lo) & (e <= lo + 39)
        ax.plot(e[seg], size[seg], color=ACCENT, lw=2.4)
    for cut in [40.5, 80.5, 120.5, 160.5]:
        ax.plot([cut, cut], [0, 42], color="k", lw=1, ls="--")
    ax.annotate("41 pupils:\ntwo classes\nof 20.5", xy=(41.3, 20.0), xytext=(47, 7.5),
                color=ORANGE, va="center",
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.4))
    ax.annotate("40 pupils:\none class of 40", xy=(39.6, 40.6), xytext=(3, 47.5),
                color=ORANGE, va="center",
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.4))
    ax.set_xlabel("enrolment in the grade")
    ax.set_ylabel("predicted class size")
    ax.set_xlim(0, 200)
    ax.set_ylim(0, 52)
    ax.set_title("A cap of 40 pupils per class creates four cutoffs")
    save(fig, "cha16_maimonides.png")


def fig_localconstant():
    """Appendix: comparing means inside the window is biased at a boundary."""
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    hs = np.array(H_GRID, float)
    ax.axhline(TAU, color=GREEN, lw=1.8, ls="--")
    ax.text(40.5, TAU - 0.2, "truth 3.0", color=GREEN, va="top", ha="right")
    ax.plot(hs, lc.mean(0), "-o", color=ORANGE, ms=5)
    ax.plot(hs, ll.mean(0), "-o", color=ACCENT, ms=5)
    ax.text(17.5, lc.mean(0)[H_GRID.index(15)] + 0.5, "difference in means\ninside the window",
            color=ORANGE, ha="right", va="bottom")
    ax.text(27, ll.mean(0)[H_GRID.index(25)] + 0.45, "local linear regression", color=ACCENT,
            ha="center", va="bottom")
    ax.set_ylim(1.6, 10.4)
    ax.set_xlabel("bandwidth $h$")
    ax.set_ylabel("mean estimate\n(500 simulated samples)")
    ax.set_xlim(0, 42)
    ax.set_title("Why a line on each side: comparing means is biased")
    save(fig, "cha16_localconstant.png")


if __name__ == "__main__":
    fig_rdplot()
    fig_potential()
    fig_three_fits()
    fig_nojump()
    fig_bandwidth()
    fig_mse()
    fig_kernel()
    fig_density()
    fig_validity()
    fig_fuzzy()
    fig_maimonides()
    fig_localconstant()
