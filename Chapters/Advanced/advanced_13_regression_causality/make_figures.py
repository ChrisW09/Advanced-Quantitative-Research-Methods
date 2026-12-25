"""Generate the matplotlib figures for the Advanced Module A13 deck
(Regression and Causality).

All figures are computed from the bundled course datasets (Wage.csv), from
clearly labelled simulations seeded with np.random.default_rng(2024), or from
published numbers that the deck cites (Angrist and Pischke 2009, Table 3.2.1);
nothing is sketched by hand. Run from anywhere:

    python "Chapters/Advanced/advanced_13_regression_causality/make_figures.py"

Output: Chapters/Advanced/advanced_13_regression_causality/images/cha13_*.png at
200 dpi. The script also prints every number that the deck quotes, with a tag.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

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


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# ------------------------------------------------------------------
# The Wage data (ISLP): 3000 male workers in the Mid-Atlantic region.
# Education has five labelled levels. For a slope "per year" we map the
# levels to approximate years of schooling. This is an approximation.
# ------------------------------------------------------------------
YEARS = {1: 10, 2: 12, 3: 14, 4: 16, 5: 18}
WAGE = pd.read_csv(DATA / "Wage.csv")
WAGE["level"] = WAGE["education"].astype(str).str[0].astype(int)
WAGE["school"] = WAGE["level"].map(YEARS)
WAGE["insured"] = (WAGE["health_ins"].astype(str).str[0] == "1").astype(int)
WAGE["info_job"] = (WAGE["jobclass"].astype(str).str[0] == "2").astype(int)

cef_edu = WAGE.groupby("level")["logwage"].agg(["size", "mean"])
m_edu = smf.ols("logwage ~ school", WAGE).fit()
for lvl, row in cef_edu.iterrows():
    print(f"[cef-edu] level {lvl} ({YEARS[lvl]} years): n = {int(row['size'])}, "
          f"mean log wage = {row['mean']:.3f}")
print(f"[cef-edu] regression of log wage on years: intercept = "
      f"{m_edu.params['Intercept']:.4f}, slope = {m_edu.params['school']:.4f}")
m_sat = smf.ols("logwage ~ C(level)", WAGE).fit()
print("[saturated] coefficients:",
      {k: round(v, 3) for k, v in m_sat.params.items()})

m_age1 = smf.ols("wage ~ age", WAGE).fit()
m_age2 = smf.ols("wage ~ age + I(age**2)", WAGE).fit()
print(f"[cef-age] linear fit: {m_age1.params['Intercept']:.1f} + "
      f"{m_age1.params['age']:.3f} age")
print(f"[cef-age] quadratic fit: {m_age2.params['Intercept']:.1f} + "
      f"{m_age2.params['age']:.3f} age {m_age2.params['I(age ** 2)']:.4f} age^2; "
      f"peak at age {-m_age2.params['age'] / (2 * m_age2.params['I(age ** 2)']):.0f}")
for a in (25, 45, 65):
    print(f"[cef-age] age {a}: n = {int((WAGE.age == a).sum())}, "
          f"mean wage {WAGE.loc[WAGE.age == a, 'wage'].mean():.1f}, "
          f"linear {m_age1.predict(pd.DataFrame({'age': [a]}))[0]:.1f}, "
          f"quadratic {m_age2.predict(pd.DataFrame({'age': [a]}))[0]:.1f}")
# Mean wage in five-year age bands. The slide text on the shape of the CEF
# (steep rise, flat part near 118, late fall) rests on these numbers.
AGE_BANDS = pd.cut(WAGE["age"], [17, 24, 29, 34, 39, 44, 49, 54, 59, 64, 80],
                   labels=["18-24", "25-29", "30-34", "35-39", "40-44", "45-49",
                           "50-54", "55-59", "60-64", "65+"])
cef_band = WAGE.groupby(AGE_BANDS, observed=True)["wage"].agg(["size", "mean"])
fit_band = (pd.DataFrame({"linear": m_age1.fittedvalues, "quadratic": m_age2.fittedvalues})
            .groupby(AGE_BANDS, observed=True).mean())
for band, row in cef_band.iterrows():
    print(f"[cef-age] ages {band}: n = {int(row['size'])}, "
          f"mean wage = {row['mean']:.1f}, linear {fit_band.loc[band, 'linear']:.1f}, "
          f"quadratic {fit_band.loc[band, 'quadratic']:.1f}")
flat = WAGE[(WAGE.age >= 40) & (WAGE.age <= 64)]
print(f"[cef-age] ages 40 to 64 together: n = {len(flat)}, "
      f"mean wage = {flat['wage'].mean():.1f}")

# Robust against conventional standard errors on the real data.
w_conv = smf.ols("wage ~ school", WAGE).fit()
w_hc1 = smf.ols("wage ~ school", WAGE).fit(cov_type="HC1")
print(f"[wage-se] wage ~ school: slope {w_conv.params['school']:.3f}, "
      f"conventional SE {w_conv.bse['school']:.3f}, HC1 SE {w_hc1.bse['school']:.3f}, "
      f"ratio {w_hc1.bse['school'] / w_conv.bse['school']:.2f}")

# Good and doubtful controls on the real data (used in the Python lab).
w_a = smf.ols("logwage ~ school", WAGE).fit(cov_type="HC1")
w_b = smf.ols("logwage ~ school + age + I(age**2)", WAGE).fit(cov_type="HC1")
w_c = smf.ols("logwage ~ school + age + I(age**2) + info_job + insured",
              WAGE).fit(cov_type="HC1")
for tag, m in [("no controls", w_a), ("+ age, age^2", w_b),
               ("+ job class, health insurance", w_c)]:
    print(f"[wage-controls] {tag}: schooling {m.params['school']:.4f} "
          f"(SE {m.bse['school']:.4f})")


def fig_cef_education():
    rng = np.random.default_rng(2024)            # jitter only, no number depends on it
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    jit = rng.uniform(-0.55, 0.55, len(WAGE))
    ax.scatter(WAGE["school"] + jit, WAGE["logwage"], s=4, color=GREY, alpha=0.22,
               linewidths=0)
    xs = np.array([9.3, 18.7])
    ax.plot(xs, m_edu.params["Intercept"] + m_edu.params["school"] * xs, color=ACCENT,
            label=f"regression line (slope {m_edu.params['school']:.3f})")
    ax.scatter([YEARS[k] for k in cef_edu.index], cef_edu["mean"], s=95, color=ORANGE,
               edgecolor="white", linewidth=1.2, zorder=4,
               label="mean log wage at each level (the CEF)")
    for lvl, row in cef_edu.iterrows():
        ax.text(YEARS[lvl], row["mean"] + 0.19, f"{row['mean']:.2f}", ha="center",
                color=ORANGE, fontweight="bold", fontsize=11,
                bbox=dict(facecolor="white", alpha=0.8, edgecolor="none", pad=1.0))
    ax.set_xticks(list(YEARS.values()))
    ax.set_xticklabels(["< HS\n(10)", "HS grad\n(12)", "some college\n(14)",
                        "college grad\n(16)", "advanced\n(18)"])
    ax.set_xlabel("education level (approximate years of schooling)")
    ax.set_ylabel("log wage")
    ax.set_ylim(3.6, 5.6)
    ax.set_title("Log wage by education level (Wage data, N = 3000)")
    ax.legend(loc="upper left", fontsize=10)
    save(fig, "cha13_cef_education.png")


def fig_cef_age():
    by_age = WAGE.groupby("age")["wage"].agg(["size", "mean"])
    by_age = by_age[by_age["size"] >= 5]
    grid = pd.DataFrame({"age": np.linspace(18, 75, 200)})
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.scatter(by_age.index, by_age["mean"], s=14 + by_age["size"] * 0.7, color=ORANGE,
               edgecolor="white", linewidth=0.8, zorder=3,
               label="mean wage at each age (the CEF)")
    ax.plot(grid["age"], m_age1.predict(grid), color=LIGHT, ls="--",
            label="linear regression")
    ax.plot(grid["age"], m_age2.predict(grid), color=ACCENT,
            label="regression with age and age$^2$")
    ax.set_xlabel("age (years)")
    ax.set_ylabel("wage (\\$1000 per year)")
    ax.set_title("Wage by age: the CEF is not a straight line")
    ax.legend(loc="lower center", fontsize=10)
    ax.set_ylim(55, 135)
    save(fig, "cha13_cef_age.png")


# ------------------------------------------------------------------
# Simulation 1: schooling, ability and log wages. True return = 0.08.
# Ability raises schooling and wages, so the short regression is biased.
# ------------------------------------------------------------------
TRUE_RETURN = 0.08


def simulate_schooling(n=4750, seed=2024):
    rng = np.random.default_rng(seed)
    ability = rng.normal(0, 1, n)
    school = np.clip(np.round(13 + 1.5 * ability + rng.normal(0, 1.5, n)), 8, 20)
    logwage = 1.40 + TRUE_RETURN * school + 0.15 * ability + rng.normal(0, 0.35, n)
    return pd.DataFrame({"logwage": logwage, "school": school, "ability": ability})


SIM = simulate_schooling()
s_short = smf.ols("logwage ~ school", SIM).fit()
s_long = smf.ols("logwage ~ school + ability", SIM).fit()
s_aux = smf.ols("ability ~ school", SIM).fit()
B_SHORT, B_LONG = s_short.params["school"], s_long.params["school"]
GAMMA, DELTA = s_long.params["ability"], s_aux.params["school"]
print(f"[ovb] short = {B_SHORT:.4f}, long = {B_LONG:.4f}, gamma = {GAMMA:.4f}, "
      f"delta = {DELTA:.4f}, long + gamma*delta = {B_LONG + GAMMA * DELTA:.4f}, "
      f"bias = {GAMMA * DELTA:.4f}")
print(f"[ovb] SE short = {s_short.bse['school']:.4f}, SE long = {s_long.bse['school']:.4f}")

# Regression anatomy: partial ability out of schooling and out of log wage.
SIM["school_res"] = smf.ols("school ~ ability", SIM).fit().resid
SIM["logwage_res"] = smf.ols("logwage ~ ability", SIM).fit().resid
b_fwl = smf.ols("logwage_res ~ school_res", SIM).fit().params["school_res"]
b_fwl_y = smf.ols("logwage ~ school_res", SIM).fit().params["school_res"]
b_cov = np.cov(SIM["logwage"], SIM["school_res"])[0, 1] / SIM["school_res"].var()
r2_sa = smf.ols("school ~ ability", SIM).fit().rsquared
print(f"[anatomy] residual on residual = {b_fwl:.4f}, logwage on residual = {b_fwl_y:.4f}, "
      f"cov/var = {b_cov:.4f}, long = {B_LONG:.4f}")
print(f"[anatomy] var(school) = {SIM['school'].var():.2f}, var(residual) = "
      f"{SIM['school_res'].var():.2f}, R2 of school on ability = {r2_sa:.2f}")


def fig_ovb():
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    rng = np.random.default_rng(2024)            # jitter only
    jit = rng.uniform(-0.3, 0.3, len(SIM))
    terc = pd.qcut(SIM["ability"], 3, labels=False)
    shades = ["#B5C2E2", "#6F86BF", ACCENT]
    names = ["low ability", "middle ability", "high ability"]
    for k in range(3):
        sub = SIM[terc == k]
        ax.scatter(sub["school"] + jit[terc == k], sub["logwage"], s=4, alpha=0.28,
                   color=shades[k], linewidths=0)
        a_k = sub["ability"].mean()                 # mean ability of the group
        xs = np.array([sub["school"].quantile(0.02), sub["school"].quantile(0.98)])
        line = s_long.params["Intercept"] + B_LONG * xs + GAMMA * a_k
        ax.plot(xs, line, color="white", lw=4.8, zorder=2)
        ax.plot(xs, line, color=shades[k], lw=2.8, zorder=3)
        ax.text(xs[1] + 0.2, line[1] - 0.02, names[k], color=["#7F92C4", "#5A73B3", ACCENT][k],
                va="top", ha="left", fontsize=11, fontweight="bold",
                bbox=dict(facecolor="white", alpha=0.75, edgecolor="none", pad=1.0), zorder=5)
        print(f"[ovb] {names[k]}: mean ability {a_k:+.2f}, mean schooling "
              f"{sub['school'].mean():.1f}")
    xs = np.array([8, 20])
    ax.plot(xs, s_short.params["Intercept"] + B_SHORT * xs, color=ORANGE, lw=2.8, zorder=4)
    ax.text(0.02, 0.96, f"All workers pooled (short regression): slope {B_SHORT:.3f}",
            transform=ax.transAxes, color=ORANGE, fontweight="bold", va="top")
    ax.text(0.02, 0.86, f"Workers of equal ability (long regression): slope {B_LONG:.3f}",
            transform=ax.transAxes, color=ACCENT, fontweight="bold", va="top")
    ax.set_xlabel("years of schooling")
    ax.set_ylabel("log hourly wage")
    ax.set_xlim(7.4, 20.6)
    ax.set_ylim(1.2, 4.3)
    ax.set_title("Simulated workers: the true return to a year of schooling is 0.08")
    save(fig, "cha13_ovb.png")


def fig_anatomy():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3))
    rng = np.random.default_rng(2024)
    jit = rng.uniform(-0.3, 0.3, len(SIM))
    ax = axes[0]
    ax.scatter(SIM["school"] + jit, SIM["logwage"], s=4, alpha=0.25, color=GREY,
               linewidths=0)
    xs = np.array([8, 20])
    ax.plot(xs, s_short.params["Intercept"] + B_SHORT * xs, color=ORANGE, lw=2.6)
    ax.text(0.04, 0.93, f"slope = {B_SHORT:.3f}", transform=ax.transAxes, color=ORANGE,
            fontweight="bold", va="top")
    ax.set_xlabel("years of schooling")
    ax.set_ylabel("log hourly wage")
    ax.set_title("Raw data")
    ax = axes[1]
    ax.scatter(SIM["school_res"], SIM["logwage_res"], s=4, alpha=0.25, color=GREY,
               linewidths=0)
    xs = np.array([SIM["school_res"].min(), SIM["school_res"].max()])
    ax.plot(xs, b_fwl * xs, color=ACCENT, lw=2.6)
    ax.text(0.04, 0.93, f"slope = {b_fwl:.3f}", transform=ax.transAxes, color=ACCENT,
            fontweight="bold", va="top")
    ax.set_xlabel("schooling, after ability is removed")
    ax.set_ylabel("log wage, after ability is removed")
    ax.set_title("After partialling out ability")
    save(fig, "cha13_anatomy.png")


# ------------------------------------------------------------------
# Published case: returns to schooling in the NLSY.
# Angrist and Pischke (2009), Mostly Harmless Econometrics, Table 3.2.1.
# NLSY 1979 cohort, 2002 survey, men, N = 2,434. Coefficient of years
# of schooling in a log-wage regression, with standard errors. Each
# column adds controls to the column before it:
# (1) none, (2) age dummies, (3) mother's and father's years of
# schooling and dummies for race and census region, (4) the AFQT test
# score, (5) occupation dummies.
# ------------------------------------------------------------------
MHE_321 = [
    ("(1) no\ncontrols", 0.132, 0.007),
    ("(2) age\ndummies", 0.131, 0.007),
    ("(3) + parents'\nschooling,\nrace, region", 0.114, 0.007),
    ("(4) + AFQT\ntest score", 0.087, 0.009),
    ("(5) + occupation\ndummies", 0.066, 0.010),
]


def fig_mhe_table():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    labels = [r[0] for r in MHE_321]
    vals = np.array([r[1] for r in MHE_321])
    ses = np.array([r[2] for r in MHE_321])
    cols = [ORANGE, ORANGE, ACCENT, ACCENT, GREY]
    x = np.arange(len(vals))
    ax.bar(x, vals, color=cols, width=0.62, yerr=1.96 * ses,
           error_kw=dict(ecolor="#333333", lw=1.2, capsize=3))
    for i, v in enumerate(vals):
        ax.text(i, v + 1.96 * ses[i] + 0.004, f"{v:.3f}", ha="center", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=11)
    ax.set_ylabel("coefficient of schooling")
    ax.set_ylim(0, 0.175)
    ax.set_title("Returns to schooling in the NLSY, by set of controls (N = 2,434 men)")
    ax.grid(axis="x", visible=False)
    for r in MHE_321:
        print(f"[mhe-3.2.1] {r[0]!r}: {r[1]:.3f} (SE {r[2]:.3f})")
    save(fig, "cha13_mhe_table.png")


# ------------------------------------------------------------------
# Simulation 2: a bad control. Schooling is assigned at random, so the
# simple regression is unbiased. Occupation is a common outcome of
# schooling and of talent. Talent also raises wages.
# ------------------------------------------------------------------
def simulate_bad_control(n=5000, seed=2024):
    rng = np.random.default_rng(seed)
    school = rng.integers(10, 19, n).astype(float)     # 10..18, assigned at random
    talent = rng.normal(0, 1, n)
    index = 0.4 * (school - 14) + 1.0 * talent + rng.normal(0, 1, n)
    office = (index > 0).astype(int)                   # white-collar job
    logwage = 1.40 + TRUE_RETURN * school + 0.25 * talent + rng.normal(0, 0.30, n)
    return pd.DataFrame({"logwage": logwage, "school": school, "talent": talent,
                         "office": office})


BAD = simulate_bad_control()
b_good = smf.ols("logwage ~ school", BAD).fit(cov_type="HC1")
b_bad = smf.ols("logwage ~ school + office", BAD).fit(cov_type="HC1")
print(f"[bad] without occupation: {b_good.params['school']:.4f} (SE {b_good.bse['school']:.4f})")
print(f"[bad] with occupation:    {b_bad.params['school']:.4f} (SE {b_bad.bse['school']:.4f}), "
      f"coefficient of office = {b_bad.params['office']:.3f}")
print(f"[bad] share with office job = {BAD['office'].mean():.2f}; share by schooling 10/14/18 = "
      + "/".join(f"{BAD.loc[BAD.school == s, 'office'].mean():.2f}" for s in (10, 14, 18)))
tal = BAD.groupby(["office", "school"])["talent"].mean().unstack(0)
print(f"[bad] mean talent, office workers: school 10 = {tal.loc[10, 1]:.2f}, "
      f"school 18 = {tal.loc[18, 1]:.2f}; other workers: school 10 = {tal.loc[10, 0]:.2f}, "
      f"school 18 = {tal.loc[18, 0]:.2f}")
print(f"[bad] corr(school, talent): all = {BAD['school'].corr(BAD['talent']):.3f}, "
      f"office = {BAD.loc[BAD.office == 1, 'school'].corr(BAD.loc[BAD.office == 1, 'talent']):.3f}, "
      f"other = {BAD.loc[BAD.office == 0, 'school'].corr(BAD.loc[BAD.office == 0, 'talent']):.3f}")


def fig_badcontrol():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.4), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axes[0]
    years = tal.index.values
    allmean = BAD.groupby("school")["talent"].mean()
    ax.plot(years, allmean.values, "-o", color=GREY, ms=5)
    ax.plot(years, tal[1].values, "-o", color=ACCENT, ms=5)
    ax.plot(years, tal[0].values, "-o", color=LIGHT, ms=5)
    ax.text(13.3, tal.loc[13, 1] + 0.16, "office job", color=ACCENT, fontweight="bold")
    ax.text(15.6, allmean.loc[16] - 0.36, "all workers", color=GREY, fontweight="bold")
    ax.text(10.1, tal.loc[11, 0] - 0.42, "other job", color="#6F86BF", fontweight="bold")
    ax.set_xlim(9.6, 18.4)
    ax.set_ylim(-1.45, 1.45)
    ax.set_xticks(range(10, 19, 2))
    ax.set_xlabel("years of schooling (assigned at random)")
    ax.set_ylabel("mean talent")
    ax.set_title("Inside an occupation, talent\nfalls with schooling")
    ax = axes[1]
    est = [b_good.params["school"], b_bad.params["school"]]
    ses = [b_good.bse["school"], b_bad.bse["school"]]
    ax.bar([0, 1], est, color=[ACCENT, ORANGE], width=0.55, yerr=[1.96 * s for s in ses],
           error_kw=dict(ecolor="#333333", lw=1.2, capsize=3))
    for i, v in enumerate(est):
        ax.text(i, v + 0.008, f"{v:.3f}", ha="center", fontweight="bold")
    ax.axhline(TRUE_RETURN, color=GREEN, ls="--", lw=1.8)
    ax.text(1.93, TRUE_RETURN + 0.002, "truth 0.08", color=GREEN, va="bottom", ha="right")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["schooling\nonly", "schooling and\noccupation"])
    ax.set_xlim(-0.5, 1.95)
    ax.set_ylim(0, 0.105)
    ax.set_ylabel("coefficient of schooling")
    ax.set_title("The control\ncreates a bias")
    ax.grid(axis="x", visible=False)
    save(fig, "cha13_badcontrol.png")


# ------------------------------------------------------------------
# Simulation 3: heteroskedasticity. The spread of the error grows with x.
# How often does the 95% confidence interval cover the true slope 0.5?
# ------------------------------------------------------------------
def slope_and_ses(x, y):
    """Slope of y on x with the conventional and the HC1 standard error."""
    n = len(x)
    xc = x - x.mean()
    b = (xc * y).sum() / (xc ** 2).sum()
    resid = y - y.mean() - b * xc
    se_conv = np.sqrt((resid ** 2).sum() / (n - 2) / (xc ** 2).sum())
    se_hc1 = np.sqrt(n / (n - 2) * ((xc ** 2) * (resid ** 2)).sum()) / (xc ** 2).sum()
    return b, se_conv, se_hc1


def simulate_hetero(n=300, reps=4000, seed=2024, spread=lambda x: np.exp(0.5 * x)):
    """Slopes and standard errors when the sd of the error is spread(x)."""
    rng = np.random.default_rng(seed)
    out = np.empty((reps, 3))
    first = None
    for r in range(reps):
        x = rng.normal(0, 1, n)
        y = 1 + 0.5 * x + rng.normal(0, 1, n) * spread(x)
        out[r] = slope_and_ses(x, y)
        if r == 0:
            first = (x, y)
    return out, first


HET, HET_FIRST = simulate_hetero()
het_cover_conv = np.mean(np.abs(HET[:, 0] - 0.5) < 1.96 * HET[:, 1])
het_cover_hc1 = np.mean(np.abs(HET[:, 0] - 0.5) < 1.96 * HET[:, 2])
print(f"[hetero] sd of the 4000 slopes = {HET[:, 0].std(ddof=1):.3f}, mean conventional SE = "
      f"{HET[:, 1].mean():.3f}, mean HC1 SE = {HET[:, 2].mean():.3f}")
print(f"[hetero] coverage of the 95% interval: conventional = {het_cover_conv:.3f}, "
      f"HC1 = {het_cover_hc1:.3f}")
# The opposite case: the errors vary most near the mean of x. The conventional
# standard error is then too large and its interval covers the truth too often.
HET_C, _ = simulate_hetero(spread=lambda x: np.exp(-0.5 * x ** 2))
print(f"[hetero-centre] errors vary most near the mean of x: sd of the slopes = "
      f"{HET_C[:, 0].std(ddof=1):.3f}, mean conventional SE = {HET_C[:, 1].mean():.3f}, "
      f"mean HC1 SE = {HET_C[:, 2].mean():.3f}")
print(f"[hetero-centre] coverage of the 95% interval: conventional = "
      f"{np.mean(np.abs(HET_C[:, 0] - 0.5) < 1.96 * HET_C[:, 1]):.3f}, HC1 = "
      f"{np.mean(np.abs(HET_C[:, 0] - 0.5) < 1.96 * HET_C[:, 2]):.3f}")
print(f"[hetero] first sample: slope {slope_and_ses(*HET_FIRST)[0]:.3f}, conventional SE "
      f"{slope_and_ses(*HET_FIRST)[1]:.3f}, HC1 SE {slope_and_ses(*HET_FIRST)[2]:.3f}")


def fig_hetero():
    x, y = HET_FIRST
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axes[0]
    ax.scatter(x, y, s=12, color=GREY, alpha=0.6, linewidths=0)
    xs = np.array([x.min(), x.max()])
    ax.plot(xs, 1 + 0.5 * xs, color=GREEN, ls="--", lw=1.8)
    ax.text(xs[1], 1 + 0.5 * xs[1] - 0.9, "true line", color=GREEN, ha="right", va="top")
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("One sample: the spread grows with $x$")
    ax = axes[1]
    vals = [het_cover_conv, het_cover_hc1]
    ax.bar([0, 1], vals, color=[ORANGE, ACCENT], width=0.55)
    for i, v in enumerate(vals):
        ax.text(i, v - 0.035, f"{100 * v:.1f}%", ha="center", fontweight="bold",
                color="white")
    ax.axhline(0.95, color=GREEN, ls="--", lw=1.8)
    ax.text(1.97, 0.957, "promised 95%", color=GREEN, va="bottom", ha="right")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["conventional", "robust (HC1)"])
    ax.set_xlim(-0.5, 2.0)
    ax.set_ylim(0.6, 1.04)
    ax.set_ylabel("coverage of the 95% interval")
    ax.set_title("4000 samples")
    ax.grid(axis="x", visible=False)
    save(fig, "cha13_hetero.png")


# ------------------------------------------------------------------
# Simulation 4: clustered data. 40 schools with 25 pupils each. A
# programme is assigned to 20 whole schools and has NO effect. Pupils of
# one school share a school effect; rho is the intraclass correlation.
# For a regressor that is fixed within groups of equal size n, the
# true variance is 1 + (n - 1) rho times the conventional variance.
# The square root of this ratio is the Moulton factor (MHE, section
# 8.2.1): conventional standard errors must be multiplied by it.
# ------------------------------------------------------------------
G, M = 40, 25                    # schools, pupils per school


def simulate_clusters(rho, reps=5000, seed=2024, G=G, M=M):
    """Return the estimate and three standard errors for each replication."""
    rng = np.random.default_rng(seed)
    treated = np.arange(G) < G // 2                       # first half of the schools
    y = (np.sqrt(rho) * rng.normal(0, 1, (reps, G, 1))
         + np.sqrt(1 - rho) * rng.normal(0, 1, (reps, G, M)))
    n1 = n0 = (G // 2) * M
    n = n1 + n0
    m1 = y[:, treated].mean(axis=(1, 2))
    m0 = y[:, ~treated].mean(axis=(1, 2))
    est = m1 - m0
    resid = y - np.where(treated[None, :, None], m1[:, None, None], m0[:, None, None])
    ss1 = (resid[:, treated] ** 2).sum(axis=(1, 2))
    ss0 = (resid[:, ~treated] ** 2).sum(axis=(1, 2))
    se_conv = np.sqrt((ss1 + ss0) / (n - 2) * (1 / n1 + 1 / n0))
    se_hc1 = np.sqrt(n / (n - 2) * (ss1 / n1 ** 2 + ss0 / n0 ** 2))
    sums = resid.sum(axis=2)                              # one residual sum per school
    cs1 = (sums[:, treated] ** 2).sum(axis=1)
    cs0 = (sums[:, ~treated] ** 2).sum(axis=1)
    corr = G / (G - 1) * (n - 1) / (n - 2)                # small-sample factor (statsmodels)
    se_clu = np.sqrt(corr * (cs1 / n1 ** 2 + cs0 / n0 ** 2))
    return est, se_conv, se_hc1, se_clu


RHO = 0.2
CL = simulate_clusters(RHO)
cl_sd = CL[0].std(ddof=1)
cl_fp = [np.mean(np.abs(CL[0] / se) > 1.96) for se in CL[1:]]
var_ratio = 1 + (M - 1) * RHO                  # true / conventional variance
moulton = np.sqrt(var_ratio)                   # Moulton factor, for standard errors
print(f"[cluster] rho = {RHO}: variance ratio 1 + (n-1) rho = {var_ratio:.1f}, "
      f"Moulton factor (its square root) = {moulton:.2f}")
print(f"[cluster] sd of the 5000 estimates = {cl_sd:.3f}; mean SE: conventional = "
      f"{CL[1].mean():.3f}, HC1 = {CL[2].mean():.3f}, clustered = {CL[3].mean():.3f}")
print(f"[cluster] ratio sd / conventional SE = {cl_sd / CL[1].mean():.2f}")
print(f"[cluster] false positives at 5%: conventional = {cl_fp[0]:.3f}, HC1 = {cl_fp[1]:.3f}, "
      f"clustered = {cl_fp[2]:.3f}")

RHOS = np.array([0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5])
ratio_sim = []                                 # simulated ratios of the variances
for rho in RHOS:
    e, sc, _, _ = simulate_clusters(rho)
    ratio_sim.append(e.var(ddof=1) / np.mean(sc ** 2))
    print(f"[moulton] rho = {rho:.2f}: variance ratio simulated {ratio_sim[-1]:.2f}, "
          f"formula {1 + (M - 1) * rho:.2f}; Moulton factor simulated "
          f"{np.sqrt(ratio_sim[-1]):.2f}, formula {np.sqrt(1 + (M - 1) * rho):.2f}")


def fig_moulton():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    grid = np.linspace(0, 0.5, 200)
    ax.plot(grid, np.sqrt(1 + (M - 1) * grid), color=ACCENT,
            label="Moulton factor $\\sqrt{1 + (n-1)\\rho}$")
    ax.scatter(RHOS, np.sqrt(ratio_sim), s=60, color=ORANGE, edgecolor="white",
               linewidth=1.0, zorder=3,
               label="simulation: true / conventional standard error")
    ax.annotate(f"$\\rho = 0.2$: factor {moulton:.2f}", xy=(0.2, moulton),
                xytext=(0.27, 1.55), color=ACCENT, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.4))
    ax.set_xlabel("intraclass correlation $\\rho$ (25 pupils per school)")
    ax.set_ylabel("conventional standard errors\nare too small by this factor")
    ax.set_ylim(0.8, 4.0)
    ax.set_title("A little correlation inside clusters has a large effect")
    ax.legend(loc="upper left", fontsize=10)
    save(fig, "cha13_moulton.png")


def fig_cluster_fp():
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    labels = ["conventional", "robust (HC1)", "clustered by school"]
    cols = [ORANGE, ORANGE, ACCENT]
    ax.barh([2, 1, 0], cl_fp, color=cols, height=0.55)
    for yv, v in zip([2, 1, 0], cl_fp):
        ax.text(v + 0.008, yv, f"{100 * v:.1f}%", va="center", fontweight="bold")
    ax.axvline(0.05, color=GREEN, ls="--", lw=1.8)
    ax.text(0.057, 2.62, "promised 5%", color=GREEN, va="center")
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels(labels)
    ax.set_ylim(-0.5, 2.9)
    ax.set_xlim(0, 0.52)
    ax.set_xlabel("share of the 5000 samples with a 'significant' effect\n"
                  "(the true effect is zero)")
    ax.set_title("False positives when a programme is assigned to whole schools")
    ax.grid(axis="y", visible=False)
    save(fig, "cha13_cluster_fp.png")


# One clustered data set for the slides and for Exercise A13.6.
# Here the programme has a true effect of 0.25 standard deviations.
def one_school_sample(seed=2024, rho=RHO, effect=0.25):
    rng = np.random.default_rng(seed)
    school = np.repeat(np.arange(G), M)
    programme = (school < G // 2).astype(int)
    score = (effect * programme + np.sqrt(rho) * rng.normal(0, 1, G)[school]
             + np.sqrt(1 - rho) * rng.normal(0, 1, G * M))
    return pd.DataFrame({"score": score, "programme": programme, "school": school})


SCH = one_school_sample()
c_conv = smf.ols("score ~ programme", SCH).fit()
c_hc1 = smf.ols("score ~ programme", SCH).fit(cov_type="HC1")
c_clu = smf.ols("score ~ programme", SCH).fit(cov_type="cluster",
                                              cov_kwds={"groups": SCH["school"]})
for tag, m in [("conventional", c_conv), ("HC1", c_hc1), ("clustered", c_clu)]:
    print(f"[school-sample] {tag}: estimate {m.params['programme']:.3f}, SE "
          f"{m.bse['programme']:.3f}, t = {m.tvalues['programme']:.2f}, p = "
          f"{m.pvalues['programme']:.3f}")
ci_clu = c_clu.conf_int().loc["programme"]
est_r, se_r = round(c_conv.params["programme"], 3), round(c_conv.bse["programme"], 3)
print(f"[school-sample] clustered 95% interval = "
      f"[{ci_clu[0]:.3f}, {ci_clu[1]:.3f}]")
print(f"[school-sample] conventional interval on the slide, {est_r:.3f} +- 1.96 x "
      f"{se_r:.3f} = {est_r - 1.96 * se_r:.3f} to {est_r + 1.96 * se_r:.3f}")
SCH["resid"] = c_conv.resid                    # programme effect removed
between = SCH.groupby("school")["resid"].mean().var(ddof=1)
within = SCH.groupby("school")["resid"].var(ddof=1).mean()
icc = (between - within / M) / (between - within / M + within)
print(f"[school-sample] estimated intraclass correlation = {icc:.2f}, "
      f"SE ratio clustered / conventional = {c_clu.bse['programme'] / c_conv.bse['programme']:.2f}")


# ------------------------------------------------------------------
# Extended Exercise A13.1: a schooling table with two confounders and
# one bad control. Parents' schooling and ability both raise schooling
# and wages. Drive is unobserved, raises wages and the chance of an
# office job, and is independent of schooling. True return: 0.08.
# ------------------------------------------------------------------
def simulate_family(n=5000, seed=2024):
    rng = np.random.default_rng(seed)
    parents = rng.normal(0, 1, n)                       # standardised
    ability = 0.5 * parents + rng.normal(0, 1, n)
    school = np.clip(np.round(13 + 0.8 * parents + 1.2 * ability
                              + rng.normal(0, 1.5, n)), 8, 20)
    drive = rng.normal(0, 1, n)                         # never observed
    office = (0.4 * (school - 13) + drive + rng.normal(0, 1, n) > 0).astype(int)
    logwage = (1.40 + 0.08 * school + 0.05 * parents + 0.12 * ability
               + 0.20 * drive + rng.normal(0, 0.30, n))
    return pd.DataFrame({"logwage": logwage, "school": school, "parents": parents,
                         "ability": ability, "office": office})


FAM = simulate_family()
EXT_SPECS = ["logwage ~ school",
             "logwage ~ school + parents",
             "logwage ~ school + parents + ability",
             "logwage ~ school + parents + ability + office"]
ext_fits = [smf.ols(f, FAM).fit() for f in EXT_SPECS]     # conventional SE
for k, m in enumerate(ext_fits, start=1):
    print(f"[ext1] column {k}: schooling {m.params['school']:.4f} "
          f"(SE {m.bse['school']:.4f})   {EXT_SPECS[k - 1]}")
e_long = ext_fits[2]
d_par = smf.ols("parents ~ school", FAM).fit().params["school"]
d_abi = smf.ols("ability ~ school", FAM).fit().params["school"]
print(f"[ext1] gamma parents {e_long.params['parents']:.4f}, delta parents {d_par:.4f}, "
      f"product {e_long.params['parents'] * d_par:.4f}")
print(f"[ext1] gamma ability {e_long.params['ability']:.4f}, delta ability {d_abi:.4f}, "
      f"product {e_long.params['ability'] * d_abi:.4f}")
print(f"[ext1] long + both products = "
      f"{e_long.params['school'] + e_long.params['parents'] * d_par + e_long.params['ability'] * d_abi:.4f}"
      f", short = {ext_fits[0].params['school']:.4f}")
fam_res = smf.ols("school ~ parents + ability", FAM).fit().resid
print(f"[ext1] anatomy: cov / var = "
      f"{np.cov(FAM['logwage'], fam_res)[0, 1] / fam_res.var():.4f}, long = "
      f"{e_long.params['school']:.4f}; var(school) {FAM['school'].var():.2f}, "
      f"var(residual) {fam_res.var():.2f}")
print(f"[ext1] share with office job {FAM['office'].mean():.2f}, coefficient of office in "
      f"column 4: {ext_fits[3].params['office']:.3f}")


# ------------------------------------------------------------------
# Appendix numbers.
# ------------------------------------------------------------------
# (a) Regression of the five level means on years, weighted by group size,
#     gives the slope of the regression on the 3000 individual workers.
_cef = WAGE.groupby("school")["logwage"].agg(["mean", "size"]).reset_index()
w_fit = smf.wls("mean ~ school", _cef, weights=_cef["size"]).fit()
u_fit = smf.ols("mean ~ school", _cef).fit()
print(f"[app-cef] five means, weighted by group size: slope {w_fit.params['school']:.4f}; "
      f"unweighted: slope {u_fit.params['school']:.4f}; all workers: {m_edu.params['school']:.4f}")

# (b) Log points and per cent.
for b in [m_edu.params["school"], m_sat.params["C(level)[T.5]"]]:
    print(f"[app-log] coefficient {b:.4f} = {100 * (np.exp(b) - 1):.1f} per cent")

# (c) Spread of the wage by education level (heteroskedasticity in the data).
print("[app-sd] sd of wage by level:",
      {YEARS[k]: round(v, 1) for k, v in WAGE.groupby("level")["wage"].std().items()})

# (c2) Variance decomposition of the log wage by education level.
_tot = WAGE["logwage"].var(ddof=0)
_between = ((WAGE.groupby("level")["logwage"].transform("mean")
             - WAGE["logwage"].mean()) ** 2).mean()
_within = WAGE.groupby("level")["logwage"].transform(lambda v: v.var(ddof=0)).mean()
print(f"[app-anova] variance of log wage {_tot:.4f} = between levels {_between:.4f} "
      f"+ within levels {_within:.4f}; share between {_between / _tot:.3f}; "
      f"R2 of the saturated model {m_sat.rsquared:.3f}")

# (c3) The four heteroskedasticity-consistent variants on wage ~ school.
for hc in ["HC0", "HC1", "HC2", "HC3"]:
    _m = smf.ols("wage ~ school", WAGE).fit(cov_type=hc)
    print(f"[app-hc] {hc}: SE of schooling {_m.bse['school']:.4f}")
print(f"[app-hc] conventional: SE of schooling {w_conv.bse['school']:.4f}")
# The same in a small sample: the first 40 workers of the simulated
# heteroskedastic data (x standard normal, spread growing with x).
_rng = np.random.default_rng(2024)
_x = _rng.normal(0, 1, 40)
_y = 1 + 0.5 * _x + _rng.normal(0, 1, 40) * np.exp(0.5 * _x)
_small = pd.DataFrame({"x": _x, "y": _y})
print("[app-hc] sample of 40: conventional "
      f"{smf.ols('y ~ x', _small).fit().bse['x']:.3f}, " +
      ", ".join(f"{hc} {smf.ols('y ~ x', _small).fit(cov_type=hc).bse['x']:.3f}"
                for hc in ["HC0", "HC1", "HC2", "HC3"]))

# (d) Regression and matching weight the same effects differently.
_rows = []
for x, n1, n0, eff in [(0, 50, 50, 2.0), (1, 10, 90, 6.0)]:
    _rows += [(x, 1, 10 + 5 * x + eff)] * n1 + [(x, 0, 10 + 5 * x)] * n0
_cell = pd.DataFrame(_rows, columns=["x", "d", "y"])
b_cell = smf.ols("y ~ d + x", _cell).fit().params["d"]
w0, w1 = 100 * 0.5 * 0.5, 100 * 0.1 * 0.9
print(f"[app-weights] regression {b_cell:.3f}; weights {w0 / (w0 + w1):.3f} and "
      f"{w1 / (w0 + w1):.3f}; weighted mean {(w0 * 2 + w1 * 6) / (w0 + w1):.3f}; "
      f"ATE {0.5 * 2 + 0.5 * 6:.2f}; ATT {(50 * 2 + 10 * 6) / 60:.2f}")

# (e) Moulton factor with unequal group sizes: 20 schools with 10 pupils
#     and 20 schools with 40 pupils, rho = 0.2, the programme in every
#     second school. Formula: 1 + (V(n_g)/nbar + nbar - 1) rho.
def unequal_sizes(rho=RHO, reps=20000, seed=2024):
    rng = np.random.default_rng(seed)
    sizes = np.array([10] * 20 + [40] * 20)
    cl = np.repeat(np.arange(len(sizes)), sizes)
    d = (cl % 2 == 0)
    n, n1, n0 = len(cl), d.sum(), (~d).sum()
    y = (np.sqrt(rho) * rng.normal(0, 1, (reps, len(sizes)))[:, cl]
         + np.sqrt(1 - rho) * rng.normal(0, 1, (reps, n)))
    m1, m0 = y[:, d].mean(axis=1), y[:, ~d].mean(axis=1)
    ss = ((y[:, d] - m1[:, None]) ** 2).sum(axis=1) + ((y[:, ~d] - m0[:, None]) ** 2).sum(axis=1)
    v_conv = ss / (n - 2) * (1 / n1 + 1 / n0)
    return (m1 - m0).var(ddof=1) / v_conv.mean(), sizes


_ratio, _sizes = unequal_sizes()
_nbar, _vn = _sizes.mean(), _sizes.var()
_formula = 1 + (_vn / _nbar + _nbar - 1) * RHO
print(f"[app-unequal] mean size {_nbar:.0f}, variance of sizes {_vn:.0f}: variance ratio "
      f"simulated {_ratio:.2f}, formula {_formula:.2f}; Moulton factor {np.sqrt(_formula):.2f}; "
      f"with equal sizes of 25: {np.sqrt(var_ratio):.2f}")

# (f) Few clusters: 10 schools instead of 40, same 25 pupils, rho = 0.2.
for g in [40, 10]:
    e, _, _, sc = simulate_clusters(RHO, G=g)
    tcrit = stats.t.ppf(0.975, g - 1)
    print(f"[app-few] {g} schools: false positives with clustered SE and 1.96: "
          f"{np.mean(np.abs(e / sc) > 1.96):.3f}; with the t critical value "
          f"{tcrit:.2f} ({g - 1} df): {np.mean(np.abs(e / sc) > tcrit):.3f}")


# ------------------------------------------------------------------
# Appendix: linear probability model against logit on the Wage data.
# Outcome: the worker has health insurance.
# ------------------------------------------------------------------
lpm = smf.ols("insured ~ school + age", WAGE).fit(cov_type="HC1")
logit = smf.logit("insured ~ school + age", WAGE).fit(disp=0)
ame = logit.get_margeff(at="overall").summary_frame()
print(f"[lpm] share insured = {WAGE['insured'].mean():.3f}")
print(f"[lpm] LPM: schooling {lpm.params['school']:.4f} (SE {lpm.bse['school']:.4f}), "
      f"age {lpm.params['age']:.4f}")
print(f"[lpm] logit average marginal effect: schooling {ame.loc['school', 'dy/dx']:.4f} "
      f"(SE {ame.loc['school', 'Std. Err.']:.4f}), age {ame.loc['age', 'dy/dx']:.4f}")
ins_share = WAGE.groupby("school")["insured"].mean()
print("[lpm] share insured by level:", {k: round(v, 3) for k, v in ins_share.items()})


def fig_lpm():
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    grid = pd.DataFrame({"school": np.linspace(9, 19, 100), "age": WAGE["age"].mean()})
    ax.plot(grid["school"], lpm.predict(grid), color=ACCENT, label="linear probability model")
    ax.plot(grid["school"], logit.predict(grid), color=ORANGE, ls="--", label="logit")
    ax.scatter(ins_share.index, ins_share.values, s=80, color=GREY, edgecolor="white",
               linewidth=1.0, zorder=3, label="observed share at each level")
    ax.set_xticks(list(YEARS.values()))
    ax.set_xlabel("approximate years of schooling (age held at its mean)")
    ax.set_ylabel("share with health insurance")
    ax.set_ylim(0.4, 1.0)
    ax.set_title("Two models, nearly the same answer")
    ax.legend(loc="lower right", fontsize=10)
    save(fig, "cha13_lpm.png")


if __name__ == "__main__":
    fig_cef_education()
    fig_cef_age()
    fig_ovb()
    fig_anatomy()
    fig_mhe_table()
    fig_badcontrol()
    fig_hetero()
    fig_moulton()
    fig_cluster_fp()
    fig_lpm()
