"""Generate the matplotlib figures for the Advanced Module A14 deck
(Instrumental Variables).

All figures are computed from clearly labelled simulations seeded with
np.random.default_rng(2024), or from published numbers that the deck cites
(Angrist and Krueger 1991, Table III, Panel B); nothing is sketched by
hand. Every number that the deck quotes
is printed with a tag, for example "[wald] first stage = 1.02". Run from
anywhere:

    python "Advanced/advanced_14_instrumental_variables/make_figures.py"

Output: Advanced/advanced_14_instrumental_variables/images/cha14_*.png at
200 dpi, sized for the 16:9 slides of the course decks.
"""

import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# The macOS Accelerate BLAS emits spurious "encountered in matmul" warnings.
warnings.filterwarnings("ignore", message=".*encountered in matmul",
                        category=RuntimeWarning)

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
DATA = ROOT / "ALL CSV FILES - 2nd Edition"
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

SEED = 2024
N = 10_000          # workers in the running sample
TAU = 0.08          # true return to one year of schooling (log points)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# ------------------------------------------------------------------
# Small estimation helpers (numpy only)
# ------------------------------------------------------------------
def ols(y, X):
    """OLS of y on the columns of X (X already holds the constant).
    Returns the coefficients and their classical standard errors."""
    b = np.linalg.solve(X.T @ X, X.T @ y)
    e = y - X @ b
    s2 = e @ e / (len(y) - X.shape[1])
    se = np.sqrt(s2 * np.diag(np.linalg.inv(X.T @ X)))
    return b, se


def tsls(y, X, Z):
    """Two-stage least squares. X holds the constant, the controls and the
    endogenous regressor; Z holds the constant, the controls and the
    instruments. The residuals use the observed X, not the fitted values:
    this is what makes the standard errors correct."""
    Xhat = Z @ np.linalg.solve(Z.T @ Z, Z.T @ X)       # first stage, all columns
    b = np.linalg.solve(Xhat.T @ X, Xhat.T @ y)        # second stage
    e = y - X @ b                                      # residuals with observed X
    s2 = e @ e / (len(y) - X.shape[1])
    se = np.sqrt(s2 * np.diag(np.linalg.inv(Xhat.T @ Xhat)))
    return b, se


def const(*cols):
    """Design matrix: a column of ones followed by the given columns."""
    return np.column_stack([np.ones(len(cols[0])), *cols])


# ------------------------------------------------------------------
# Simulation 1 (running example): schooling and log earnings.
# Ability is unobserved and raises both schooling and earnings.
# The instrument is a school reform: people born after it had to stay
# one year longer at school. True return to schooling = 0.08.
# ------------------------------------------------------------------
def simulate_schooling(rng, n=N, pi=1.0, tau=TAU, kappa=0.0):
    """One sample of workers. pi = effect of the reform on schooling (years),
    kappa = direct effect of the reform on earnings (0 = exclusion holds)."""
    ability = rng.normal(0, 1, n)                 # unobserved
    parent = rng.normal(0, 1, n)                  # parents' education, observed
    reform = rng.binomial(1, 0.5, n)              # born after the reform
    school = (11 + pi * reform + 1.5 * ability + 0.8 * parent
              + rng.normal(0, 1.5, n))
    lwage = (1.5 + tau * school + 0.15 * ability + 0.10 * parent
             + kappa * reform + rng.normal(0, 0.4, n))
    return pd.DataFrame({"lwage": lwage, "school": school, "reform": reform,
                         "parent": parent, "ability": ability})


DF = simulate_schooling(np.random.default_rng(SEED))
Y = DF["lwage"].values
S = DF["school"].values
Zr = DF["reform"].values
Xp = DF["parent"].values
Ab = DF["ability"].values

b_ols, se_ols = ols(Y, const(S))
b_olsx, se_olsx = ols(Y, const(S, Xp))
b_long, se_long = ols(Y, const(S, Xp, Ab))
print(f"[ols] short regression lwage ~ school: slope = {b_ols[1]:.3f} (SE {se_ols[1]:.4f})")
print(f"[ols] with parents' education:         slope = {b_olsx[1]:.3f} (SE {se_olsx[1]:.4f})")
print(f"[ols] with ability too (not feasible):  slope = {b_long[1]:.3f} (SE {se_long[1]:.4f})")
VAR_S = 1.0**2 * 0.25 + 1.5**2 + 0.8**2 + 1.5**2
PLIM_OLS = TAU + (0.15 * 1.5 + 0.10 * 0.8) / VAR_S
print(f"[ols] probability limit of the short slope = {PLIM_OLS:.4f}")

S0, S1 = S[Zr == 0].mean(), S[Zr == 1].mean()
Y0, Y1 = Y[Zr == 0].mean(), Y[Zr == 1].mean()
FIRST = S1 - S0
REDUCED = Y1 - Y0
WALD = REDUCED / FIRST
print(f"[wald] n = {N}, born after the reform: {int(Zr.sum())}, before: {int((1 - Zr).sum())}")
print(f"[wald] mean schooling  before {S0:.2f}, after {S1:.2f}: first stage = {FIRST:.2f}")
print(f"[wald] mean log wage   before {Y0:.3f}, after {Y1:.3f}: reduced form = {REDUCED:.3f}")
print(f"[wald] Wald estimate = {REDUCED:.4f} / {FIRST:.4f} = {WALD:.3f}")

b_fs, se_fs = ols(S, const(Zr))
b_rf, se_rf = ols(Y, const(Zr))
F_FIRST = (b_fs[1] / se_fs[1]) ** 2
_cov = 1.5 * 0.15 + 0.8 * 0.10                   # Cov(schooling, error) in the model
_var = 1.0**2 * 0.25 + 1.5**2 + 0.8**2 + 1.5**2  # Var(schooling) in the model
print(f"[ols] in the model Cov(D, error) = {_cov:.3f}, Var(D) = {_var:.2f}, "
      f"bias = {_cov / _var:.3f}, limit of OLS = {TAU + _cov / _var:.3f}")
print(f"[first] school ~ reform: coefficient = {b_fs[1]:.3f} (SE {se_fs[1]:.3f}), "
      f"t = {b_fs[1] / se_fs[1]:.2f}, F = {F_FIRST:.0f}")
print(f"[reduced] lwage ~ reform: coefficient = {b_rf[1]:.3f} (SE {se_rf[1]:.4f}), "
      f"t = {b_rf[1] / se_rf[1]:.1f}")
R2_FIRST = np.corrcoef(S, Zr)[0, 1] ** 2
print(f"[first] share of the variation in schooling explained by the reform = {R2_FIRST:.3f}")

b_iv, se_iv = tsls(Y, const(S), const(Zr))
b_ivx, se_ivx = tsls(Y, const(S, Xp), const(Zr, Xp))
print(f"[2sls] no controls:            {b_iv[1]:.3f} (SE {se_iv[1]:.4f}), "
      f"95% CI [{b_iv[1] - 1.96 * se_iv[1]:.3f}, {b_iv[1] + 1.96 * se_iv[1]:.3f}]")
print(f"[2sls] with parents' education: {b_ivx[1]:.3f} (SE {se_ivx[1]:.4f}), "
      f"95% CI [{b_ivx[1] - 1.96 * se_ivx[1]:.3f}, {b_ivx[1] + 1.96 * se_ivx[1]:.3f}]")
b_fsx, se_fsx = ols(S, const(Zr, Xp))
print(f"[first] with parents' education: coefficient = {b_fsx[1]:.3f} "
      f"(SE {se_fsx[1]:.3f}), F = {(b_fsx[1] / se_fsx[1]) ** 2:.0f}")
b_bal, se_bal = ols(Xp, const(Zr))
print(f"[balance] parent ~ reform: coefficient = {b_bal[1]:.3f} (SE {se_bal[1]:.3f}), "
      f"t = {b_bal[1] / se_bal[1]:.2f}")
b_rfx, se_rfx = ols(Y, const(Zr, Xp))
print(f"[reduced] with parents' education: coefficient = {b_rfx[1]:.4f} "
      f"(SE {se_rfx[1]:.4f}), t = {b_rfx[1] / se_rfx[1]:.1f}")

# The manual two-step: regress the outcome on the fitted schooling.
S_HAT = const(Zr) @ b_fs
b_man, se_man = ols(Y, const(S_HAT))
print(f"[manual] second stage on fitted schooling: {b_man[1]:.3f} "
      f"(SE {se_man[1]:.4f}); correct SE = {se_iv[1]:.4f}; "
      f"ratio = {se_man[1] / se_iv[1]:.2f}")


def fig_confounded():
    pick = np.random.default_rng(1).choice(N, 1500, replace=False)
    hi = Ab[pick] > 0
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.scatter(S[pick][~hi], Y[pick][~hi], s=8, alpha=0.5, color=GREY,
               linewidths=0, label="ability below average")
    ax.scatter(S[pick][hi], Y[pick][hi], s=8, alpha=0.5, color=ACCENT,
               linewidths=0, label="ability above average")
    xs = np.array([4.5, 18.5])
    ax.plot(xs, b_ols[0] + b_ols[1] * xs, color=ORANGE,
            label=f"OLS line, slope {b_ols[1]:.3f}")
    ax.plot(xs, Y.mean() + TAU * (xs - S.mean()), color=GREEN, ls="--",
            label=f"true effect, slope {TAU:.3f}")
    ax.set_xlabel("years of schooling")
    ax.set_ylabel("log hourly wage")
    ax.set_xlim(4, 19)
    ax.set_ylim(1.0, 4.5)
    ax.set_title("Schooling and earnings in the simulated sample")
    ax.legend(loc="upper left", ncol=2, columnspacing=1.2, handlelength=1.6,
              borderaxespad=0.2)
    save(fig, "cha14_confounded.png")


def fig_ols_n():
    big = simulate_schooling(np.random.default_rng(SEED), n=200_000)
    sizes = [100, 300, 1000, 3000, 10_000, 30_000, 100_000, 200_000]
    est, half = [], []
    for n in sizes:
        b, se = ols(big["lwage"].values[:n], const(big["school"].values[:n]))
        est.append(b[1])
        half.append(1.96 * se[1])
        print(f"[ols-n] n = {n:>7}: slope = {b[1]:.3f} +/- {1.96 * se[1]:.3f}")
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.errorbar(sizes, est, yerr=half, fmt="o", color=ORANGE, capsize=4,
                ms=6, lw=1.8)
    ax.axhline(TAU, color=GREEN, ls="--")
    ax.axhline(PLIM_OLS, color=ORANGE, ls=":", lw=1.5)
    ax.text(110, TAU - 0.004, "true effect 0.080", color=GREEN, va="top")
    ax.text(200_000, PLIM_OLS + 0.006, f"OLS converges to {PLIM_OLS:.3f}",
            color=ORANGE, ha="right", va="bottom")
    ax.set_xscale("log")
    ax.set_xlabel("sample size (log scale)")
    ax.set_ylabel("OLS slope with 95% interval")
    ax.set_ylim(0.04, 0.24)
    ax.set_title("OLS slope by sample size")
    save(fig, "cha14_ols_n.png")


def fig_wald():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3))
    panels = [
        (axes[0], S, "years of schooling", "First stage: schooling",
         f"first stage\n= {FIRST:.2f} years", "{:.2f}"),
        (axes[1], Y, "log hourly wage", "Reduced form: earnings",
         f"reduced form\n= {REDUCED:.3f}", "{:.3f}"),
    ]
    for ax, v, ylab, title, note, fmt in panels:
        m0, m1 = v[Zr == 0].mean(), v[Zr == 1].mean()
        h0 = 1.96 * v[Zr == 0].std(ddof=1) / np.sqrt((Zr == 0).sum())
        h1 = 1.96 * v[Zr == 1].std(ddof=1) / np.sqrt((Zr == 1).sum())
        ax.errorbar([0], [m0], yerr=[h0], fmt="o", color=GREY, capsize=5, ms=9)
        ax.errorbar([1], [m1], yerr=[h1], fmt="o", color=ACCENT, capsize=5, ms=9)
        ax.plot([0, 1], [m0, m0], color=GREY, ls=":", lw=1.4)
        ax.annotate("", xy=(1, m1), xytext=(1, m0),
                    arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2,
                                    shrinkA=6, shrinkB=6))
        ax.text(1.09, (m0 + m1) / 2, note, color=ORANGE, va="center",
                fontweight="bold")
        ax.text(-0.1, m0, fmt.format(m0), color=GREY, ha="right", va="center")
        ax.text(0.9, m1, fmt.format(m1), color=ACCENT, ha="right", va="center")
        pad = 0.45 * (m1 - m0)
        ax.set_ylim(m0 - pad, m1 + pad)
        ax.set_xlim(-0.6, 1.95)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["born before\nthe reform", "born after\nthe reform"])
        ax.set_ylabel(ylab)
        ax.set_title(title)
    save(fig, "cha14_wald.png")


def fig_iv_line():
    pick = np.random.default_rng(1).choice(N, 2500, replace=False)
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.scatter(S[pick], Y[pick], s=7, alpha=0.22, color=GREY, linewidths=0)
    xs = np.array([8.6, 14.4])
    ax.plot(xs, b_ols[0] + b_ols[1] * xs, color=ORANGE)
    ax.plot(xs, b_iv[0] + b_iv[1] * xs, color=ACCENT)
    ax.plot(xs, Y.mean() + TAU * (xs - S.mean()), color=GREEN, ls="--", lw=1.8)
    ax.scatter([S0, S1], [Y0, Y1], s=110, color=ACCENT, zorder=5,
               edgecolor="white", linewidths=1.5)
    ax.annotate("mean of those born\nbefore the reform", xy=(S0, Y0),
                xytext=(9.75, 2.66), color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=1))
    ax.annotate("mean of those born\nafter the reform", xy=(S1, Y1),
                xytext=(13.3, 2.17), color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=1))
    ax.text(14.45, b_ols[0] + b_ols[1] * 14.4, f"OLS, slope {b_ols[1]:.3f}",
            color=ORANGE, va="center")
    ax.text(14.45, b_iv[0] + b_iv[1] * 14.4 + 0.012, f"IV, slope {b_iv[1]:.3f}",
            color=ACCENT, va="bottom")
    ax.text(14.45, Y.mean() + TAU * (14.4 - S.mean()) - 0.012,
            f"truth, slope {TAU:.3f}", color=GREEN, va="top")
    ax.set_xlim(8.5, 16.4)
    ax.set_ylim(1.98, 2.9)
    ax.set_xlabel("years of schooling")
    ax.set_ylabel("log hourly wage")
    ax.set_title("The IV line connects the two group means")
    save(fig, "cha14_iv_line.png")


# ------------------------------------------------------------------
# Sampling distributions of OLS and IV over many samples of the same size
# ------------------------------------------------------------------
def slope(y, x):
    return np.cov(x, y)[0, 1] / np.var(x, ddof=1)


def sampling_distributions(reps=2000):
    rng = np.random.default_rng(SEED)
    out_ols, out_iv = np.empty(reps), np.empty(reps)
    for r in range(reps):
        d = simulate_schooling(rng)
        y, s, z = d["lwage"].values, d["school"].values, d["reform"].values
        out_ols[r] = slope(y, s)
        out_iv[r] = ((y[z == 1].mean() - y[z == 0].mean())
                     / (s[z == 1].mean() - s[z == 0].mean()))
    return out_ols, out_iv


MC_OLS, MC_IV = sampling_distributions()
print(f"[mc] 2000 samples of n = {N}: OLS mean {MC_OLS.mean():.3f}, sd {MC_OLS.std(ddof=1):.4f}")
print(f"[mc] 2000 samples of n = {N}: IV  mean {MC_IV.mean():.3f}, sd {MC_IV.std(ddof=1):.4f}")
print(f"[mc] ratio of the two standard deviations = {MC_IV.std(ddof=1) / MC_OLS.std(ddof=1):.1f}")


def fig_sampling():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    bins = np.linspace(0.045, 0.150, 71)
    ax.hist(MC_IV, bins=bins, color=ACCENT, alpha=0.85)
    ax.hist(MC_OLS, bins=bins, color=ORANGE, alpha=0.9)
    ax.axvline(TAU, color=GREEN, ls="--")
    top = ax.get_ylim()[1]
    ax.text(TAU - 0.0015, top * 0.96, "true effect\n0.080", color=GREEN,
            ha="right", va="top")
    ax.text(0.094, top * 0.50, f"IV: mean {MC_IV.mean():.3f},\nsd {MC_IV.std(ddof=1):.4f}",
            color=ACCENT, va="center")
    ax.text(MC_OLS.mean() - 0.004, top * 0.80,
            f"OLS: mean {MC_OLS.mean():.3f},\nsd {MC_OLS.std(ddof=1):.4f}",
            color=ORANGE, ha="right", va="center")
    ax.set_xlabel("estimated return to one year of schooling")
    ax.set_ylabel("number of samples")
    ax.set_title("OLS and IV estimates in 2,000 simulated samples")
    save(fig, "cha14_sampling.png")


# ------------------------------------------------------------------
# Weak instruments: the same model with a smaller effect of the reform
# ------------------------------------------------------------------
WEAK_N = 1000
WEAK_PIS = [0.15, 0.45, 1.5]
WEAK_LABELS = ["weak", "moderate", "strong"]


def weak_simulation(reps=5000):
    res = {}
    for pi in WEAK_PIS:
        rng = np.random.default_rng(SEED)
        est, fstat, cover = np.empty(reps), np.empty(reps), np.empty(reps)
        for r in range(reps):
            d = simulate_schooling(rng, n=WEAK_N, pi=pi)
            y, s, z = d["lwage"].values, d["school"].values, d["reform"].values
            bf, sf = ols(s, const(z))
            b, se = tsls(y, const(s), const(z))
            est[r], fstat[r] = b[1], (bf[1] / sf[1]) ** 2
            cover[r] = abs(b[1] - TAU) <= 1.96 * se[1]
        res[pi] = dict(est=est, F=fstat, cover=cover.mean())
    return res


WEAK = weak_simulation()
for pi, lab in zip(WEAK_PIS, WEAK_LABELS):
    w = WEAK[pi]
    q05, q50, q95 = np.percentile(w["est"], [5, 50, 95])
    print(f"[weak] {lab:8s} first stage {pi:.2f} years, n = {WEAK_N}: "
          f"mean F = {w['F'].mean():.1f}, median F = {np.median(w['F']):.1f}, "
          f"median estimate = {q50:.3f}, 5%-95% range [{q05:.2f}, {q95:.2f}], "
          f"share with F > 10 = {(w['F'] > 10).mean():.2f}, "
          f"coverage of the 95% interval = {w['cover']:.3f}, "
          f"share outside [-0.4, 0.6] = {((w['est'] < -0.4) | (w['est'] > 0.6)).mean():.3f}")
_m = WEAK[0.45]
print(f"[weak] moderate instrument, samples with F > 10: median estimate = "
      f"{np.median(_m['est'][_m['F'] > 10]):.3f}; samples with F <= 10: "
      f"{np.median(_m['est'][_m['F'] <= 10]):.3f}")
SD_FIRST_ERR = np.sqrt(1.5**2 + 0.8**2 + 1.5**2)   # sd of schooling given the reform
print(f"[weak] standard error of the first stage at n = {WEAK_N}: "
      f"{SD_FIRST_ERR / np.sqrt(WEAK_N * 0.25):.3f} years")
PLIM_OLS_WEAK = TAU + (0.15 * 1.5 + 0.10 * 0.8) / (0.15**2 * 0.25 + 1.5**2 + 0.8**2 + 1.5**2)
print(f"[weak] OLS limit when the first stage is 0.15: {PLIM_OLS_WEAK:.3f}")


# ------------------------------------------------------------------
# Appendix: Anderson-Rubin confidence set with one binary instrument.
# tau0 is in the set if the instrument has no significant coefficient in
# a regression of (Y - tau0 * D) on the instrument. This is a quadratic
# inequality in tau0, solved here in closed form.
# ------------------------------------------------------------------
def anderson_rubin(y, d, z, crit=1.96):
    n, n1 = len(y), z.sum()
    rho = y[z == 1].mean() - y[z == 0].mean()          # reduced form
    pi = d[z == 1].mean() - d[z == 0].mean()           # first stage
    ry = y - np.where(z == 1, y[z == 1].mean(), y[z == 0].mean())
    rd = d - np.where(z == 1, d[z == 1].mean(), d[z == 0].mean())
    q = crit**2 * (1 / n1 + 1 / (n - n1)) / (n - 2)
    a, b, c = pi**2 - q * (rd @ rd), -2 * (rho * pi - q * (ry @ rd)), rho**2 - q * (ry @ ry)
    f_first = pi**2 / ((rd @ rd) / (n - 2) * (1 / n1 + 1 / (n - n1)))
    disc = b**2 - 4 * a * c
    roots = sorted([(-b - np.sqrt(disc)) / (2 * a), (-b + np.sqrt(disc)) / (2 * a)]) \
        if disc >= 0 else None
    return dict(rho=rho, pi=pi, F=f_first, bounded=a > 0, roots=roots)


AR_MAIN = anderson_rubin(Y, S, Zr)
print(f"[ar] running sample: first-stage F = {AR_MAIN['F']:.0f}, Anderson-Rubin 95% set = "
      f"[{AR_MAIN['roots'][0]:.3f}, {AR_MAIN['roots'][1]:.3f}] "
      f"(usual interval [{b_iv[1] - 1.96 * se_iv[1]:.3f}, {b_iv[1] + 1.96 * se_iv[1]:.3f}])")
_w = simulate_schooling(np.random.default_rng(SEED), n=WEAK_N, pi=0.45)
_yw, _sw, _zw = _w["lwage"].values, _w["school"].values, _w["reform"].values
AR_WEAK = anderson_rubin(_yw, _sw, _zw)
_bw, _sew = tsls(_yw, const(_sw), const(_zw))
print(f"[ar] first sample with first stage 0.45, n = {WEAK_N}: estimated first stage = "
      f"{AR_WEAK['pi']:.3f}, F = {AR_WEAK['F']:.1f}, 2SLS = {_bw[1]:.3f} (SE {_sew[1]:.3f}), "
      f"usual interval [{_bw[1] - 1.96 * _sew[1]:.3f}, {_bw[1] + 1.96 * _sew[1]:.3f}], "
      f"Anderson-Rubin set bounded: {AR_WEAK['bounded']}, roots = "
      + (f"[{AR_WEAK['roots'][0]:.3f}, {AR_WEAK['roots'][1]:.3f}]" if AR_WEAK['roots'] else "none"))
_w2 = simulate_schooling(np.random.default_rng(SEED), n=WEAK_N, pi=0.15)
AR_WEAK2 = anderson_rubin(_w2["lwage"].values, _w2["school"].values, _w2["reform"].values)
_bw2, _sew2 = tsls(_w2["lwage"].values, const(_w2["school"].values), const(_w2["reform"].values))
print(f"[ar] first sample with first stage 0.15, n = {WEAK_N}: 2SLS = {_bw2[1]:.3f} "
      f"(SE {_sew2[1]:.3f}), usual interval [{_bw2[1] - 1.96 * _sew2[1]:.3f}, "
      f"{_bw2[1] + 1.96 * _sew2[1]:.3f}]")
print(f"[ar] first sample with first stage 0.15, n = {WEAK_N}: estimated first stage = "
      f"{AR_WEAK2['pi']:.3f}, F = {AR_WEAK2['F']:.1f}, set bounded: {AR_WEAK2['bounded']}. "
      + (f"The set holds every value outside ({AR_WEAK2['roots'][0]:.3f}, "
         f"{AR_WEAK2['roots'][1]:.3f})" if AR_WEAK2['roots'] else "The set is the whole line"))


def fig_weak():
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.2), sharey=False)
    bins = np.linspace(-0.4, 0.6, 61)
    for ax, pi, lab in zip(axes, WEAK_PIS, WEAK_LABELS):
        w = WEAK[pi]
        q05, q50, q95 = np.percentile(w["est"], [5, 50, 95])
        ax.hist(np.clip(w["est"], -0.4, 0.6), bins=bins, color=ACCENT, alpha=0.85)
        ax.axvline(TAU, color=GREEN, ls="--", lw=1.8)
        ax.set_title(f"{lab.capitalize()}: F about {w['F'].mean():.0f}", fontsize=12)
        ax.set_xlabel("2SLS estimate")
        ax.set_yticks([])
        ax.grid(False)
        ax.text(0.97, 0.95, f"median {q50:.3f}\n90% of estimates\nin [{q05:.2f}, {q95:.2f}]",
                transform=ax.transAxes, ha="right", va="top", fontsize=10.5)
        ax.set_xlim(-0.4, 0.6)
        ax.set_xticks([-0.4, -0.2, 0, 0.2, 0.4])
        ax.set_ylim(0, ax.get_ylim()[1] * 1.28)   # room for the text
    axes[0].set_ylabel("number of samples")
    axes[0].text(0.05, 0.60, "dashed line:\ntrue effect\n0.08", color=GREEN,
                 transform=axes[0].transAxes, ha="left", va="center", fontsize=10.5)
    save(fig, "cha14_weak.png")


# ------------------------------------------------------------------
# Simulation 2: a job-coaching programme offered by lottery.
# Three compliance types with different effects: LATE is not the ATE.
# ------------------------------------------------------------------
LOT_N = 20_000
SHARES = {"always-taker": 0.30, "complier": 0.40, "never-taker": 0.30}
EFFECTS = {"always-taker": 5.0, "complier": 2.0, "never-taker": 1.0}
BASE = {"always-taker": 22.0, "complier": 20.0, "never-taker": 19.0}


def simulate_lottery(rng, n=LOT_N):
    """Monthly earnings in 100 euros. offer = the randomised offer of coaching,
    coached = who takes it up. The type of a person is not observed."""
    kind = rng.choice(list(SHARES), size=n, p=list(SHARES.values()))
    offer = rng.binomial(1, 0.5, n)
    coached = np.where(kind == "always-taker", 1,
                       np.where(kind == "complier", offer, 0))
    y0 = np.array([BASE[k] for k in kind]) + rng.normal(0, 2, n)
    effect = np.array([EFFECTS[k] for k in kind])
    earn = y0 + effect * coached
    return pd.DataFrame({"earn": earn, "coached": coached, "offer": offer,
                         "kind": kind, "effect": effect})


LOT = simulate_lottery(np.random.default_rng(SEED))
Lz, Ld, Ly = LOT["offer"].values, LOT["coached"].values, LOT["earn"].values
TAKE1, TAKE0 = Ld[Lz == 1].mean(), Ld[Lz == 0].mean()
ITT = Ly[Lz == 1].mean() - Ly[Lz == 0].mean()
LATE_HAT = ITT / (TAKE1 - TAKE0)
ATE_TRUE = sum(SHARES[k] * EFFECTS[k] for k in SHARES)
ATE_SAMPLE = LOT["effect"].mean()
NAIVE = Ly[Ld == 1].mean() - Ly[Ld == 0].mean()
b_liv, se_liv = tsls(Ly, const(Ld), const(Lz))
print(f"[late] n = {LOT_N}; sample shares: "
      + ", ".join(f"{k} {np.mean(LOT['kind'] == k):.3f}" for k in SHARES))
print(f"[late] take-up with offer = {TAKE1:.3f}, without offer = {TAKE0:.3f}, "
      f"first stage = {TAKE1 - TAKE0:.3f}")
print(f"[late] mean earnings with offer = {Ly[Lz == 1].mean():.2f}, "
      f"without = {Ly[Lz == 0].mean():.2f}, ITT = {ITT:.2f}")
print(f"[late] ITT with three decimals = {ITT:.3f}; Wald / IV = {ITT:.3f} / "
      f"{TAKE1 - TAKE0:.3f} = {LATE_HAT:.2f} (SE {se_liv[1]:.2f}), 95% CI "
      f"[{LATE_HAT - 1.96 * se_liv[1]:.2f}, {LATE_HAT + 1.96 * se_liv[1]:.2f}]; "
      f"true complier effect = {EFFECTS['complier']:.1f}")
print(f"[late] mean earnings of the coached = {Ly[Ld == 1].mean():.2f}, "
      f"of those not coached = {Ly[Ld == 0].mean():.2f}")
print(f"[late] share coached overall = {Ld.mean():.3f}, share offered = {Lz.mean():.3f}; "
      f"share of the coached who are compliers = "
      f"{Lz.mean() * (TAKE1 - TAKE0) / Ld.mean():.2f}")
print(f"[late] true ATE = {ATE_TRUE:.1f} (sample {ATE_SAMPLE:.2f}); "
      f"naive coached vs not coached = {NAIVE:.2f}")
# The naive gap = average effect on the coached + gap in earnings without coaching.
# In the design half of the compliers are coached (those with the offer).
_sh_c = {"always-taker": SHARES["always-taker"], "complier": SHARES["complier"] / 2}
_sh_u = {"complier": SHARES["complier"] / 2, "never-taker": SHARES["never-taker"]}
ATT_DESIGN = sum(_sh_c[k] * EFFECTS[k] for k in _sh_c) / sum(_sh_c.values())
GAP0_DESIGN = (sum(_sh_c[k] * BASE[k] for k in _sh_c) / sum(_sh_c.values())
               - sum(_sh_u[k] * BASE[k] for k in _sh_u) / sum(_sh_u.values()))
_y0 = Ly - LOT["effect"].values * Ld
print(f"[late] design: average effect on the coached = {ATT_DESIGN:.1f}, "
      f"gap without coaching = {GAP0_DESIGN:.1f}, sum = {ATT_DESIGN + GAP0_DESIGN:.1f}")
print(f"[late] sample: average effect on the coached = "
      f"{LOT['effect'].values[Ld == 1].mean():.2f}, gap without coaching = "
      f"{_y0[Ld == 1].mean() - _y0[Ld == 0].mean():.2f}")
print(f"[late] implied shares: always-takers {TAKE0:.2f}, "
      f"never-takers {1 - TAKE1:.2f}, compliers {TAKE1 - TAKE0:.2f}")


def fig_types():
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    a, c, n_ = TAKE0, TAKE1 - TAKE0, 1 - TAKE1      # shares revealed by take-up
    rows = {"offer": 1, "no offer": 0}
    for lab, yy in rows.items():
        treated_c = lab == "offer"
        ax.barh(yy, a, left=0, color=ACCENT, edgecolor="white", height=0.62)
        ax.barh(yy, c, left=a, color=ACCENT if treated_c else "#D9D9D9",
                edgecolor="white", height=0.62)
        ax.barh(yy, n_, left=a + c, color="#D9D9D9", edgecolor="white", height=0.62)
        ax.text(a / 2, yy, "always-takers\ncoached", color="white", ha="center",
                va="center", fontsize=10.5)
        ax.text(a + c / 2, yy, "compliers\n" + ("coached" if treated_c else "not coached"),
                color="white" if treated_c else "#333333", ha="center", va="center",
                fontsize=10.5)
        ax.text(a + c + n_ / 2, yy, "never-takers\nnot coached", color="#333333",
                ha="center", va="center", fontsize=10.5)
    ax.text(1.02, 1, f"take-up {TAKE1:.0%}", va="center", color=ACCENT, fontweight="bold")
    ax.text(1.02, 0, f"take-up {TAKE0:.0%}", va="center", color=ACCENT, fontweight="bold")
    ax.annotate("", xy=(a, 0.5), xytext=(a + c, 0.5),
                arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2))
    ax.text(a + c / 2, 0.5, f"difference = compliers = {TAKE1 - TAKE0:.0%}",
            color=ORANGE, ha="center", va="center", fontweight="bold",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["no offer\n($Z=0$)", "offer\n($Z=1$)"])
    ax.set_xlim(0, 1.24)
    ax.set_ylim(-0.45, 1.45)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("share of the population")
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_title("Who is coached with and without the offer")
    save(fig, "cha14_types.png")


def fig_late():
    fig, ax = plt.subplots(figsize=(7.6, 3.3))
    kinds = list(SHARES)
    left = 0.0
    for k in kinds:
        w = SHARES[k]
        col = ACCENT if k == "complier" else LIGHT
        ax.bar(left + w / 2, EFFECTS[k], width=w * 0.94, color=col)
        ax.text(left + w / 2, EFFECTS[k] + 0.12, f"{EFFECTS[k]:.0f}", ha="center",
                fontweight="bold", color=ACCENT if k == "complier" else "#4A4A4A")
        left += w
    ax.hlines(ATE_TRUE, 0, 1, color=GREEN, ls="--", lw=1.8)
    ax.text(1.015, ATE_TRUE + 0.08, f"average effect (ATE) = {ATE_TRUE:.1f}", color=GREEN,
            va="center")
    ax.hlines(LATE_HAT, 0, 1, color=ACCENT, lw=1.8)
    ax.text(1.015, LATE_HAT - 0.08, f"IV estimate = {LATE_HAT:.2f}", color=ACCENT, va="center")
    ax.hlines(NAIVE, 0, 1, color=ORANGE, ls=":", lw=2)
    ax.text(1.015, NAIVE, f"coached minus not\ncoached = {NAIVE:.2f}", color=ORANGE,
            va="center")
    ax.set_xticks([0.15, 0.5, 0.85])
    ax.set_xticklabels(["always-takers\n(30%)", "compliers\n(40%)", "never-takers\n(30%)"])
    ax.set_xlim(0, 1.52)
    ax.set_ylim(0, max(NAIVE, 5) + 1.0)
    ax.set_ylabel("effect of coaching on earnings")
    ax.grid(axis="x", visible=False)
    ax.set_title("IV finds the effect for compliers")
    save(fig, "cha14_late.png")


# ------------------------------------------------------------------
# A violated exclusion restriction: the reform also moves earnings directly
# ------------------------------------------------------------------
def fig_exclusion():
    kappas = np.linspace(0, 0.03, 7)
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    for pi, col, lab in [(1.0, ACCENT, "first stage 1.0 year"),
                         (0.2, ORANGE, "first stage 0.2 years")]:
        # One very large sample per first stage. A direct effect kappa adds
        # kappa to the reduced form and leaves the first stage unchanged.
        d = simulate_schooling(np.random.default_rng(SEED), n=2_000_000, pi=pi)
        y, s, z = d["lwage"].values, d["school"].values, d["reform"].values
        rf0 = y[z == 1].mean() - y[z == 0].mean()
        fs0 = s[z == 1].mean() - s[z == 0].mean()
        dots = (rf0 + kappas) / fs0
        ax.plot(kappas, TAU + kappas / pi, color=col)
        ax.scatter(kappas, dots, color=col, s=36, zorder=4)
        ax.text(kappas[-1] + 0.0006, TAU + kappas[-1] / pi, lab, color=col, va="center")
        print(f"[exclusion] first stage {pi}: direct effect 0.01 gives "
              f"{TAU + 0.01 / pi:.3f} (formula), {dots[2]:.3f} (simulated, n = 2 million); "
              f"direct effect 0.02 gives {TAU + 0.02 / pi:.3f} (formula), {dots[4]:.3f} (simulated)")
    ax.axhline(TAU, color=GREEN, ls="--", lw=1.8)
    ax.text(0.0002, TAU - 0.004, "true effect 0.080", color=GREEN, va="top")
    ax.set_xlim(0, 0.041)
    ax.set_xticks([0, 0.01, 0.02, 0.03])
    ax.set_ylim(0.06, 0.24)
    ax.set_xlabel("direct effect of the reform on log earnings (should be 0)")
    ax.set_ylabel("what IV estimates")
    ax.set_title("A weak first stage magnifies a violated exclusion restriction")
    save(fig, "cha14_exclusion.png")


# ------------------------------------------------------------------
# Published numbers: quarter of birth. Angrist and Krueger (1991),
# Quarterly Journal of Economics 106(4), Table III, Panel B: men born
# 1930-39, 1980 Census, N = 327,509, first quarter against quarters 2 to 4.
# (Mostly Harmless Econometrics, Table 4.1.2, compares half-years and has
# other numbers. They are not used here.)
# ------------------------------------------------------------------
QOB = dict(educ_q1=12.6881, educ_rest=12.7969, lw_q1=5.8916, lw_rest=5.9027)


def fig_qob():
    d_educ = QOB["educ_q1"] - QOB["educ_rest"]
    d_lw = QOB["lw_q1"] - QOB["lw_rest"]
    print(f"[qob] difference in schooling = {d_educ:.4f}, in log weekly wage = {d_lw:.4f}, "
          f"Wald = {d_lw / d_educ:.4f}")
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3))
    panels = [
        (axes[0], QOB["educ_rest"], QOB["educ_q1"], "years of education",
         "First stage: schooling", f"\u2212{abs(d_educ):.3f} years", "{:.2f}"),
        (axes[1], QOB["lw_rest"], QOB["lw_q1"], "log weekly wage",
         "Reduced form: earnings", f"\u2212{abs(d_lw):.4f}", "{:.4f}"),
    ]
    for ax, rest, q1, ylab, title, note, fmt in panels:
        ax.scatter([0], [rest], s=90, color=GREY, zorder=3)
        ax.scatter([1], [q1], s=90, color=ACCENT, zorder=3)
        ax.plot([0, 1], [rest, rest], color=GREY, ls=":", lw=1.4)
        ax.annotate("", xy=(1, q1), xytext=(1, rest),
                    arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2,
                                    shrinkA=6, shrinkB=6))
        ax.text(1.09, (rest + q1) / 2, note, color=ORANGE, va="center", fontweight="bold")
        ax.text(-0.1, rest, fmt.format(rest), color=GREY, ha="right", va="center")
        ax.text(0.9, q1, fmt.format(q1), color=ACCENT, ha="right", va="center")
        pad = 0.45 * abs(rest - q1)
        ax.set_ylim(q1 - pad, rest + pad)
        ax.set_xlim(-0.6, 1.95)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["born in quarters\n2, 3 or 4", "born in the\nfirst quarter"])
        ax.set_ylabel(ylab)
        ax.set_title(title)
    save(fig, "cha14_qob.png")


# ------------------------------------------------------------------
# Appendix: measurement error in the regressor (attenuation bias)
# ------------------------------------------------------------------
def fig_attenuation():
    rng = np.random.default_rng(SEED)
    n, beta = 200_000, 0.5
    xstar = rng.normal(0, 1, n)
    y = 1 + beta * xstar + rng.normal(0, 1, n)
    u1 = rng.normal(0, 1, n)
    u2 = rng.normal(0, 1, n)
    ratios = np.linspace(0, 2, 9)            # noise variance / signal variance
    b_ols_, b_iv_ = [], []
    for r in ratios:
        x1 = xstar + np.sqrt(r) * u1         # the regressor we observe
        x2 = xstar + np.sqrt(r) * u2         # a second, independent measurement
        b_ols_.append(slope(y, x1))
        b_iv_.append(np.cov(x2, y)[0, 1] / np.cov(x2, x1)[0, 1])
    print("[attenuation] noise/signal 1.0: OLS = "
          f"{b_ols_[4]:.3f} (formula {beta / 2:.3f}), IV = {b_iv_[4]:.3f}; true slope {beta}")
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    grid = np.linspace(0, 2, 100)
    ax.plot(grid, beta / (1 + grid), color=ORANGE, lw=1.6)
    ax.scatter(ratios, b_ols_, color=ORANGE, s=42, zorder=4)
    ax.scatter(ratios, b_iv_, color=ACCENT, s=42, zorder=4)
    ax.hlines(beta, 0, 2, color=GREEN, ls="--", lw=1.8)
    ax.text(2.06, beta + 0.055, "true slope 0.5 (dashed)", color=GREEN, va="center")
    ax.text(2.06, beta - 0.03, "IV with a second\nmeasurement", color=ACCENT, va="top")
    ax.text(2.06, b_ols_[-1], "OLS", color=ORANGE, va="center")
    ax.set_xlim(-0.05, 2.95)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_ylim(0, 0.62)
    ax.set_xlabel("variance of the measurement error / variance of the true regressor")
    ax.set_ylabel("estimated slope")
    ax.set_title("Measurement error pulls OLS towards zero")
    save(fig, "cha14_attenuation.png")


# ------------------------------------------------------------------
# Appendix: many weak instruments pull 2SLS towards OLS
# ------------------------------------------------------------------
def fig_many_weak(reps=600):
    n, k = 1000, 20
    sig2_xi = 1.5**2 + 1.5**2                 # variance of the first-stage error
    bias0 = 0.15 * 1.5 / sig2_xi              # OLS bias when the instruments explain nothing
    f_pop = np.array([0.5, 1, 2, 4, 8, 16, 32])
    means = []
    for f in f_pop:
        c = np.sqrt(f * sig2_xi / n)          # every instrument has coefficient c
        rng = np.random.default_rng(SEED)
        est, f_sample, est_ols = np.empty(reps), np.empty(reps), np.empty(reps)
        for r in range(reps):
            zmat = rng.normal(0, 1, (n, k))
            ability = rng.normal(0, 1, n)
            school = 11 + zmat.sum(axis=1) * c + 1.5 * ability + rng.normal(0, 1.5, n)
            lw = 1.5 + TAU * school + 0.15 * ability + rng.normal(0, 0.4, n)
            b, _ = tsls(lw, const(school), const(zmat))
            est[r] = b[1]
            # F statistic of the first stage in this sample (all 20 instruments)
            zc = const(zmat)
            resid = school - zc @ np.linalg.solve(zc.T @ zc, zc.T @ school)
            rss, tss = resid @ resid, ((school - school.mean()) ** 2).sum()
            f_sample[r] = ((tss - rss) / k) / (rss / (n - k - 1))
            est_ols[r] = slope(lw, school)
        means.append(est.mean())
        print(f"[many] population F = {f:>4}: mean sample F = {f_sample.mean():.1f}, "
              f"mean 2SLS = {est.mean():.3f}, formula = {TAU + bias0 / (f + 1):.3f}, "
              f"mean OLS = {est_ols.mean():.3f}")
    print(f"[many] OLS limit when the instruments explain nothing "
          f"(no parents' education in this simulation) = {TAU + bias0:.3f}")
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    grid = np.linspace(0.4, 34, 200)
    ax.plot(grid, TAU + bias0 / (grid + 1), color=ACCENT, lw=1.6)
    ax.scatter(f_pop, means, color=ACCENT, s=46, zorder=4)
    ax.axhline(TAU, color=GREEN, ls="--", lw=1.8)
    ax.axhline(TAU + bias0, color=ORANGE, ls=":", lw=2)
    ax.text(34, TAU + bias0 + 0.002,
            f"OLS limit with irrelevant instruments {TAU + bias0:.3f}", color=ORANGE,
            ha="right", va="bottom")
    ax.text(34, TAU - 0.002, "true effect 0.080", color=GREEN, ha="right", va="top")
    ax.text(9, TAU + bias0 / 10 + 0.006, "curve: this OLS bias divided by $F+1$",
            color=ACCENT, va="bottom")
    ax.set_xscale("log")
    ax.set_xticks([0.5, 1, 2, 4, 8, 16, 32])
    ax.set_xticklabels(["0.5", "1", "2", "4", "8", "16", "32"])
    ax.set_ylim(0.07, 0.14)
    ax.set_xlabel("first-stage $F$ in the population (20 instruments, log scale)")
    ax.set_ylabel("mean 2SLS estimate")
    ax.set_title("Twenty weak instruments: 2SLS moves towards OLS")
    save(fig, "cha14_many_weak.png")


if __name__ == "__main__":
    fig_confounded()
    fig_ols_n()
    fig_wald()
    fig_qob()
    fig_iv_line()
    fig_sampling()
    fig_weak()
    fig_types()
    fig_late()
    fig_exclusion()
    fig_attenuation()
    fig_many_weak()
