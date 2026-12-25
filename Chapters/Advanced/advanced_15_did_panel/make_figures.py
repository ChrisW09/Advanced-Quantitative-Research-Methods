"""Generate the matplotlib figures for the Advanced Module A15 deck
(Difference-in-Differences and Panel Data).

All figures are computed from clearly labelled simulations seeded with
np.random.default_rng(2024), or from published cell means that the deck cites
(Card and Krueger 1994, Table 3); nothing is sketched by hand. The script also
prints every number that the deck quotes, each with a tag. Run from anywhere:

    python "Chapters/Advanced/advanced_15_did_panel/make_figures.py"

Output: Chapters/Advanced/advanced_15_did_panel/images/cha15_*.png at 200 dpi.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from scipy.optimize import minimize

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
DATA = ROOT / "ALL CSV FILES - 2nd Edition"   # not used here: this module is simulation-based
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
# 1. Card and Krueger (1994), Table 3: published cell means
#    (full-time-equivalent employment per fast-food restaurant).
# ------------------------------------------------------------------
CK = dict(pa0=23.33, pa1=21.17, nj0=20.44, nj1=21.03)
ck_nj = CK["nj1"] - CK["nj0"]
ck_pa = CK["pa1"] - CK["pa0"]
ck_did = ck_nj - ck_pa
print(f"[ck] change NJ = {ck_nj:+.2f}, change PA = {ck_pa:+.2f}, "
      f"DiD from the rounded means = {ck_did:.2f} (published: 2.76)")
print(f"[ck] cross-section after = {CK['nj1'] - CK['pa1']:+.2f}, "
      f"cross-section before = {CK['nj0'] - CK['pa0']:+.2f}")


def fig_card_krueger():
    cf = CK["nj0"] + ck_pa                      # New Jersey if it had followed Pennsylvania
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.plot([0, 1], [CK["pa0"], CK["pa1"]], "-o", color=GREY, ms=7)
    ax.plot([0, 1], [CK["nj0"], CK["nj1"]], "-o", color=ACCENT, ms=7)
    ax.plot([0, 1], [CK["nj0"], cf], "--o", color=LIGHT, ms=7)
    ax.annotate("", xy=(1.0, CK["nj1"]), xytext=(1.0, cf),
                arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2))
    ax.text(1.04, (CK["nj1"] + cf) / 2 - 0.2, "difference-in-\ndifferences",
            color=ORANGE, va="center", fontweight="bold")
    ax.text(-0.05, CK["pa0"], f"Pennsylvania\n(control): {CK['pa0']:.2f}", color=GREY,
            ha="right", va="center")
    ax.text(-0.05, CK["nj0"], f"New Jersey\n(treated): {CK['nj0']:.2f}", color=ACCENT,
            ha="right", va="center")
    ax.text(1.04, CK["pa1"] + 0.3, f"{CK['pa1']:.2f}", color=GREY, va="bottom")
    ax.text(1.04, CK["nj1"] - 0.15, f"{CK['nj1']:.2f}", color=ACCENT, va="top")
    ax.text(1.04, cf, f"{cf:.2f}: New Jersey if it had\nfollowed Pennsylvania",
            color="#6F86C2", va="top")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["before the rise\n(early 1992)", "after the rise\n(late 1992)"])
    ax.set_xlim(-0.72, 1.95)
    ax.set_ylim(17.2, 24.4)
    ax.set_ylabel("FTE employment per restaurant")
    ax.set_title("Fast-food employment in two neighbouring states")
    save(fig, "cha15_card_krueger.png")


# ------------------------------------------------------------------
# 2. The running example: an apprenticeship subsidy in 20 of 40 states.
#    Outcome: youth employment rate in per cent. True effect = 2.0 points.
#    The same function builds the variant in which parallel trends fails.
# ------------------------------------------------------------------
LAM = np.array([0, .6, 1.1, -.4, .5, 1.2, 1.9, 2.3, 2.8, 3.4])   # common year effects
TRUE_EFFECT = 2.0


def make_panel(rng, effect=2.0, trend_gap=0.0):
    """40 states, 2010-2019. States 0-19 get the subsidy from 2015.
    State levels differ, all states share the year effects LAM, and the
    errors of one state are correlated over time (AR(1) with 0.7)."""
    S, T = 40, 10
    year = 2010 + np.arange(T)
    treat = (np.arange(S) < 20).astype(int)
    post = (year >= 2015).astype(int)
    alpha = 50 + 3 * treat + rng.normal(0, 3, S)          # state levels
    e = np.empty((S, T))
    e[:, 0] = rng.normal(0, 1.2, S)
    for t in range(1, T):                                 # AR(1) errors
        e[:, t] = 0.7 * e[:, t - 1] + rng.normal(0, 1.2 * np.sqrt(0.51), S)
    y = (alpha[:, None] + LAM + effect * np.outer(treat, post)
         + trend_gap * np.outer(treat, np.arange(T)) + e)
    df = pd.DataFrame({"state": np.repeat(np.arange(S), T),
                       "year": np.tile(year, S), "y": y.ravel()})
    df["treat"] = (df.state < 20).astype(int)
    df["post"] = (df.year >= 2015).astype(int)
    df["did"] = df.treat * df.post
    return df


def cluster(model, df):
    return model.fit(cov_type="cluster", cov_kwds={"groups": df["state"]})


def add_event_dummies(df):
    """lead5..lead2 and lag0..lag4: treated state in a given year relative to 2015.
    The year before the subsidy (2014, event time -1) is the reference."""
    names = []
    for k in range(-5, 5):
        if k == -1:
            continue
        name = f"lead{-k}" if k < 0 else f"lag{k}"
        df[name] = ((df.year - 2015 == k) & (df.treat == 1)).astype(int)
        names.append(name)
    return names


def event_study(df):
    names = add_event_dummies(df)
    m = cluster(smf.ols("y ~ " + " + ".join(names) + " + C(state) + C(year)", data=df), df)
    k = np.array([-5, -4, -3, -2, 0, 1, 2, 3, 4])
    return k, m.params[names].values, m.bse[names].values


PANEL = make_panel(np.random.default_rng(2024))
cells = PANEL.groupby(["treat", "post"])["y"].mean().unstack()
c0, c1, t0, t1 = cells.loc[0, 0], cells.loc[0, 1], cells.loc[1, 0], cells.loc[1, 1]
did_hand = (t1 - t0) - (c1 - c0)
print(f"[panel] cell means: control {c0:.2f} -> {c1:.2f}, treated {t0:.2f} -> {t1:.2f}")
print(f"[panel] before-after (treated) = {t1 - t0:.2f}, treated-control (after) = {t1 - c1:.2f}, "
      f"DiD = {did_hand:.2f}, truth = {TRUE_EFFECT:.1f}")
print(f"[panel] control change = {c1 - c0:.2f}, level gap before = {t0 - c0:.2f}")

m_did = cluster(smf.ols("y ~ treat * post", data=PANEL), PANEL)
for nm in ["Intercept", "treat", "post", "treat:post"]:
    print(f"[reg] {nm:<11} coef {m_did.params[nm]:7.3f}  clustered SE {m_did.bse[nm]:.3f}")
ci = m_did.conf_int().loc["treat:post"]
print(f"[reg] 95% CI of treat:post = [{ci[0]:.2f}, {ci[1]:.2f}]")
# Without state effects the conventional standard error is the larger one.
m_did_conv = smf.ols("y ~ treat * post", data=PANEL).fit()
print(f"[reg] treat:post  conventional SE {m_did_conv.bse['treat:post']:.3f}, "
      f"clustered SE {m_did.bse['treat:post']:.3f}, coefficients K = {len(m_did.params)}")

m_fe_conv = smf.ols("y ~ did + C(state) + C(year)", data=PANEL).fit()
m_fe = cluster(smf.ols("y ~ did + C(state) + C(year)", data=PANEL), PANEL)
print(f"[twfe] tau = {m_fe.params['did']:.3f}, conventional SE {m_fe_conv.bse['did']:.3f} "
      f"(t = {m_fe_conv.tvalues['did']:.1f}), clustered SE {m_fe.bse['did']:.3f} "
      f"(t = {m_fe.tvalues['did']:.1f})")
n_dum = sum(nm.startswith("C(") for nm in m_fe.params.index)
print(f"[twfe] coefficients K = {len(m_fe.params)}, of which {n_dum} state and year dummies. "
      f"statsmodels scales the clustered variance by (N-1)/(N-K): "
      f"{m_did.bse['treat:post']:.3f} x sqrt((400-4)/(400-{len(m_fe.params)})) = "
      f"{m_did.bse['treat:post'] * np.sqrt((400 - 4) / (400 - len(m_fe.params))):.3f}")

# Aggregation for few clusters (Bertrand, Duflo and Mullainathan 2004): one value
# before and one value after the start for each state, then a t test of the changes.
agg = PANEL.groupby(["state", "treat", "post"])["y"].mean().unstack()
agg_change = (agg[1] - agg[0]).reset_index(name="change")
ch_t = agg_change.loc[agg_change.treat == 1, "change"]
ch_c = agg_change.loc[agg_change.treat == 0, "change"]
agg_df = len(ch_t) + len(ch_c) - 2
agg_se = np.sqrt(((len(ch_t) - 1) * ch_t.var() + (len(ch_c) - 1) * ch_c.var()) / agg_df
                 * (1 / len(ch_t) + 1 / len(ch_c)))
print(f"[aggregate] difference of the mean changes = {ch_t.mean() - ch_c.mean():.3f}, "
      f"SE {agg_se:.3f}, {agg_df} degrees of freedom, "
      f"t = {(ch_t.mean() - ch_c.mean()) / agg_se:.2f}")


def within(s, df):
    """Subtract state means and year means (balanced panel)."""
    return (s - s.groupby(df.state).transform("mean")
            - s.groupby(df.year).transform("mean") + s.mean())


y_w, d_w = within(PANEL.y, PANEL), within(PANEL.did, PANEL)
print(f"[twfe] by hand after demeaning: tau = {(d_w * y_w).sum() / (d_w ** 2).sum():.3f}")

ES_K, ES_B, ES_SE = event_study(PANEL)
for k, b, s in zip(ES_K, ES_B, ES_SE):
    print(f"[event] k = {k:+d}: {b:6.2f}  (SE {s:.2f})")
print(f"[event] mean of the leads = {ES_B[:4].mean():.2f}, mean of the lags = {ES_B[4:].mean():.2f}")


def fig_panel_means():
    g = PANEL.groupby(["year", "treat"])["y"].mean().unstack()
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.plot(g.index, g[0], "-o", color=GREY, ms=5)
    ax.plot(g.index, g[1], "-o", color=ACCENT, ms=5)
    ax.axvline(2014.5, color="k", lw=1, ls=":")
    ax.text(2014.58, g[0].min() - 0.3, "subsidy starts\nin 20 states", fontsize=10, va="bottom")
    ax.text(2019.15, g[1].iloc[-1], "20 states with\nthe subsidy", color=ACCENT, va="center")
    ax.text(2019.15, g[0].iloc[-1], "20 states\nwithout", color=GREY, va="center")
    ax.set_xlim(2009.6, 2021.4)
    ax.set_xticks(range(2010, 2020))
    ax.set_ylabel("youth employment rate (%)")
    ax.set_title("Mean outcome of the two groups of states (simulated)")
    save(fig, "cha15_panel_means.png")


def fig_three_estimators():
    names = ["before and after\n(treated states only)", "treated against control\n(from 2015 only)",
             "difference-in-\ndifferences"]
    vals = [t1 - t0, t1 - c1, did_hand]
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.bar(names, vals, color=[ORANGE, ORANGE, ACCENT], width=0.55)
    for i, v in enumerate(vals):
        ax.text(i, v - 0.18, f"{v:.2f}", ha="center", va="top", color="white", fontweight="bold")
    ax.axhline(TRUE_EFFECT, color=GREEN, lw=2, ls="--")
    ax.text(2.36, TRUE_EFFECT + 0.15, "true effect\n2.0", color=GREEN, ha="left", va="bottom")
    ax.set_xlim(-0.5, 3.0)
    ax.set_ylim(0, max(vals) * 1.12)
    ax.set_ylabel("estimated effect (points)")
    ax.set_title("Three comparisons on the same simulated data")
    save(fig, "cha15_three_estimators.png")


def draw_event(ax, k, b, se, color=ACCENT):
    kk = np.concatenate([k[:4], [-1], k[4:]])
    bb = np.concatenate([b[:4], [0.0], b[4:]])
    ss = np.concatenate([se[:4], [0.0], se[4:]])
    ax.axhline(0, color="k", lw=1)
    ax.axvline(-0.5, color="k", lw=1, ls=":")
    ax.errorbar(kk, bb, yerr=1.96 * ss, fmt="o", color=color, capsize=4, lw=1.8, ms=6)
    ax.plot(kk, bb, color=color, lw=1.2, alpha=0.6)
    ax.set_xticks(range(-5, 5))
    ax.set_xlabel("years relative to the start of the subsidy")


def fig_event_study():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    draw_event(ax, ES_K, ES_B, ES_SE)
    ax.axhline(TRUE_EFFECT, color=GREEN, lw=2, ls="--", xmin=0.52)
    ax.text(4.35, 3.08, "dashed: true effect 2.0", color=GREEN, ha="right", va="bottom")
    ax.text(-3.6, -1.6, "before: estimates near zero", color=GREY, ha="center")
    ax.text(-1.0, -0.22, "reference\nyear", fontsize=10, ha="center", va="top")
    ax.set_ylim(-2.0, 3.6)
    ax.set_ylabel("difference to control (points)")
    ax.set_title("Event study: one estimate per year, with 95% intervals")
    save(fig, "cha15_event_study.png")


# The variant in which parallel trends fails: no effect at all, but the treated
# states gain 0.4 points per year relative to the others. Same random draws.
BAD = make_panel(np.random.default_rng(2024), effect=0.0, trend_gap=0.4)
bad_cells = BAD.groupby(["treat", "post"])["y"].mean().unstack()
bad_did = (bad_cells.loc[1, 1] - bad_cells.loc[1, 0]) - (bad_cells.loc[0, 1] - bad_cells.loc[0, 0])
m_bad = cluster(smf.ols("y ~ treat * post", data=BAD), BAD)
BAD_K, BAD_B, BAD_SE = event_study(BAD)
print(f"[bad] DiD = {bad_did:.2f} (clustered SE {m_bad.bse['treat:post']:.2f}), true effect = 0, "
      f"trend gap 0.4 per year")
for k, b, s in zip(BAD_K, BAD_B, BAD_SE):
    print(f"[bad-event] k = {k:+d}: {b:6.2f}  (SE {s:.2f})")


def fig_pretrend_fail():
    g = BAD.groupby(["year", "treat"])["y"].mean().unstack()
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.4))
    ax = axes[0]
    ax.plot(g.index, g[0], "-o", color=GREY, ms=4)
    ax.plot(g.index, g[1], "-o", color=ACCENT, ms=4)
    ax.axvline(2014.5, color="k", lw=1, ls=":")
    ax.text(2019.2, g[1].iloc[-1], "treated", color=ACCENT, va="center")
    ax.text(2019.2, g[0].iloc[-1], "control", color=GREY, va="center")
    ax.set_xlim(2009.6, 2021.6)
    ax.set_xticks([2010, 2012, 2014, 2016, 2018])
    ax.set_ylabel("youth employment rate (%)")
    ax.set_title("The gap widens before 2015")
    ax = axes[1]
    draw_event(ax, BAD_K, BAD_B, BAD_SE, color=ORANGE)
    ax.set_ylabel("difference to control (points)")
    ax.set_title("The estimates rise through zero")
    ax.text(-3.2, 1.2, "a trend, with no\nbreak in 2015", color=ORANGE, ha="center", fontsize=11)
    save(fig, "cha15_pretrend_fail.png")


# ------------------------------------------------------------------
# 3. Fixed effects: police and crime in 8 cities over 10 years.
#    Within a city, one more officer lowers crime by 1.2. Across cities,
#    high-crime cities employ more police, so the pooled slope is positive.
# ------------------------------------------------------------------
def make_cities(rng):
    C, T = 8, 10
    a = np.linspace(34, 69, C)                              # city crime level
    police = 14 + 0.22 * (a[:, None] - 34) + rng.normal(0, 1.3, (C, T))
    crime = a[:, None] - 1.2 * (police - 14) + rng.normal(0, 1.5, (C, T))
    return pd.DataFrame({"city": np.repeat(np.arange(C), T), "year": np.tile(np.arange(T), C),
                         "police": police.ravel(), "crime": crime.ravel()})


CITIES = make_cities(np.random.default_rng(2024))
pooled = smf.ols("crime ~ police", data=CITIES).fit()
fe_city = smf.ols("crime ~ police + C(city)", data=CITIES).fit()
print(f"[fe] pooled slope = {pooled.params['police']:.2f}, within-city slope = "
      f"{fe_city.params['police']:.2f}, truth = -1.2")


def fig_fixed_effects():
    cmap = plt.get_cmap("cividis")
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    b_w = fe_city.params["police"]
    for c, d in CITIES.groupby("city"):
        col = cmap(c / 7 * 0.9)
        ax.scatter(d.police, d.crime, s=22, color=col, alpha=0.85)
        xs = np.array([d.police.min() - 0.3, d.police.max() + 0.3])
        ax.plot(xs, d.crime.mean() + b_w * (xs - d.police.mean()), color=col, lw=1.6)
    xs = np.array([CITIES.police.min(), CITIES.police.max()])
    ax.plot(xs, pooled.params["Intercept"] + pooled.params["police"] * xs, color=ORANGE, lw=2.6)
    ax.text(24.7, 57.5, f"all cities pooled:\nslope {pooled.params['police']:+.2f}",
            color=ORANGE, va="center", fontweight="bold")
    ax.text(11.6, 56, f"within each city:\nslope {b_w:+.2f}".replace("-", "\u2212"),
            color=ACCENT, fontweight="bold")
    ax.set_xlim(11.2, 29.0)
    ax.set_ylim(29, 66)
    ax.set_xlabel("police officers per 10,000 residents")
    ax.set_ylabel("crimes per 1,000 residents")
    ax.set_title("Eight cities, ten years each (one colour per city)")
    save(fig, "cha15_fixed_effects.png")


# ------------------------------------------------------------------
# 4. Placebo laws: no effect anywhere, a random half of the states "passes a law".
#    How often is the two-way fixed-effects estimate significant at 5%?
# ------------------------------------------------------------------
def placebo_rates(rho, reps=2000, N=40, T=10, sd=1.2):
    rng = np.random.default_rng(2024)
    e = np.empty((reps, N, T))
    e[:, :, 0] = rng.normal(0, sd, (reps, N))
    for t in range(1, T):
        e[:, :, t] = rho * e[:, :, t - 1] + rng.normal(0, sd * np.sqrt(1 - rho ** 2), (reps, N))
    y = rng.normal(0, 3, (reps, N, 1)) + e                   # state levels plus errors
    treat = np.zeros((reps, N))
    pick = np.argsort(rng.random((reps, N)), axis=1)[:, :N // 2]
    np.put_along_axis(treat, pick, 1.0, axis=1)
    post = (np.arange(T) >= T // 2).astype(float)
    D = treat[:, :, None] * post[None, None, :]

    def dm(a):                                               # two-way demeaning
        return a - a.mean(2, keepdims=True) - a.mean(1, keepdims=True) + a.mean((1, 2), keepdims=True)

    Dw, yw = dm(D), dm(y)
    sdd = (Dw ** 2).sum((1, 2))
    tau = (Dw * yw).sum((1, 2)) / sdd
    res = yw - tau[:, None, None] * Dw
    K = N + T                                                # N + T - 1 effects and one slope
    se_conv = np.sqrt((res ** 2).sum((1, 2)) / (N * T - K) / sdd)
    score = (Dw * res).sum(2)                                # one sum per state
    se_cl = np.sqrt((score ** 2).sum(1) / sdd ** 2 * N / (N - 1) * (N * T - 1) / (N * T - K))
    return (np.abs(tau / se_conv) > 1.96).mean(), (np.abs(tau / se_cl) > 1.96).mean()


RHOS = [0.0, 0.2, 0.4, 0.6, 0.8]
PLACEBO = np.array([placebo_rates(r) for r in RHOS])
for r, (a, b) in zip(RHOS, PLACEBO):
    print(f"[placebo] rho = {r:.1f}: false positives conventional {100 * a:.1f}%, "
          f"clustered {100 * b:.1f}%")
p07 = placebo_rates(0.7)
print(f"[placebo] rho = 0.7 (the running example): conventional {100 * p07[0]:.1f}%, "
      f"clustered {100 * p07[1]:.1f}%")


def fig_placebo_laws():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.plot(RHOS, 100 * PLACEBO[:, 0], "-o", color=ORANGE, ms=7)
    ax.plot(RHOS, 100 * PLACEBO[:, 1], "-o", color=ACCENT, ms=7)
    ax.axhline(5, color="k", lw=1, ls="--")
    ax.text(0.98, 1.3, "nominal level 5%", fontsize=10, ha="center")
    ax.text(0.86, 100 * PLACEBO[-1, 0] - 3.0, "conventional\nstandard errors", color=ORANGE,
            va="center", fontweight="bold")
    ax.text(0.83, 100 * PLACEBO[-1, 1] + 5.5, "clustered\nby state", color=ACCENT,
            va="center", fontweight="bold")
    for r, a in zip(RHOS[1:], PLACEBO[1:, 0]):
        ax.text(r, 100 * a + 2.0, f"{100 * a:.0f}%", color=ORANGE, ha="center")
    ax.set_xlim(-0.05, 1.12)
    ax.set_ylim(0, 40)
    ax.set_xticks(RHOS)
    ax.set_xlabel("correlation of a state's errors from one year to the next")
    ax.set_ylabel("significant placebo laws (%)")
    ax.set_title("2000 placebo laws per point: how often is 'no effect' rejected?")
    save(fig, "cha15_placebo_laws.png")


# ------------------------------------------------------------------
# 5. Staggered adoption: 20 early adopters (from period 3), 20 late adopters
#    (from period 8), 20 never treated. The effect grows by 1 per period.
# ------------------------------------------------------------------
def make_staggered(rng, n_per=20, T=10):
    rows, uid = [], 0
    for cohort, g in [("early", 3), ("late", 8), ("never", 99)]:
        for _ in range(n_per):
            a = rng.normal(0, 2)
            for t in range(1, T + 1):
                d = int(t >= g)
                eff = float(t - g + 1) if d else 0.0         # 1, 2, 3, ... after adoption
                rows.append((uid, cohort, g, t, d, eff, 10 + a + 0.5 * t + eff + rng.normal(0, 1)))
            uid += 1
    return pd.DataFrame(rows, columns=["unit", "cohort", "g", "t", "d", "eff", "y"])


def clean_did(df):
    """One DiD per cohort and period, each against units that are not yet treated
    in that period; then the average over all treated cells."""
    out = []
    for g in sorted(df.loc[df.g < 99, "g"].unique()):
        tr = df[df.g == g]
        for t in range(g, df.t.max() + 1):
            ct = df[df.g > t]                                 # not yet treated at t
            dd = ((tr[tr.t == t].y.mean() - tr[tr.t == g - 1].y.mean())
                  - (ct[ct.t == t].y.mean() - ct[ct.t == g - 1].y.mean()))
            out.append((g, t, dd, int((tr.t == t).sum())))
    o = pd.DataFrame(out, columns=["g", "t", "att", "n"])
    return o, float(np.average(o.att, weights=o.n))


STAG = make_staggered(np.random.default_rng(2024))
stag_true = STAG.loc[STAG.d == 1, "eff"].mean()
stag_twfe = smf.ols("y ~ d + C(unit) + C(t)", data=STAG).fit().params["d"]
STAG_CELLS, stag_clean = clean_did(STAG)
print(f"[stag] true average effect on treated observations = {stag_true:.2f}")
print(f"[stag] two-way fixed effects = {stag_twfe:.2f}, clean controls = {stag_clean:.2f}")


def twfe_on(df):
    return smf.ols("y ~ d + C(unit) + C(t)", data=df).fit().params["d"]


def bacon(df):
    """Goodman-Bacon (2021) decomposition for the three-group example:
    four 2x2 comparisons, their estimates and their weights."""
    T = df.t.max()
    n = df.groupby("cohort")["unit"].nunique() / df.unit.nunique()      # group shares
    Dbar = {"early": (T - 3 + 1) / T, "late": (T - 8 + 1) / T}          # share of periods treated
    dw = within_gen(df.d, df)
    VD = (dw ** 2).mean()
    rows = []
    for k in ["early", "late"]:                                          # treated vs never treated
        sub = df[df.cohort.isin([k, "never"])]
        nk, nu = n[k], n["never"]
        nku = nk / (nk + nu)
        s = (nk + nu) ** 2 * nku * (1 - nku) * Dbar[k] * (1 - Dbar[k]) / VD
        rows.append((f"{k} vs never treated", twfe_on(sub), s))
    nk, nl = n["early"], n["late"]
    nkl = nk / (nk + nl)
    Dk, Dl = Dbar["early"], Dbar["late"]
    pair = df[df.cohort.isin(["early", "late"])]
    # early adopters as the treated group, late adopters as controls: periods before 8
    s1 = ((nk + nl) * (1 - Dl)) ** 2 * nkl * (1 - nkl) * ((Dk - Dl) / (1 - Dl)) * ((1 - Dk) / (1 - Dl)) / VD
    rows.append(("early vs late (not yet treated)", twfe_on(pair[pair.t < 8]), s1))
    # late adopters as the treated group, early adopters (already treated) as controls: periods from 3
    s2 = ((nk + nl) * Dk) ** 2 * nkl * (1 - nkl) * (Dl / Dk) * ((Dk - Dl) / Dk) / VD
    rows.append(("late vs early (already treated)", twfe_on(pair[pair.t >= 3]), s2))
    return pd.DataFrame(rows, columns=["comparison", "estimate", "weight"])


def within_gen(s, df):
    return (s - s.groupby(df.unit).transform("mean")
            - s.groupby(df.t).transform("mean") + s.mean())


BACON = bacon(STAG)
for _, r in BACON.iterrows():
    print(f"[bacon] {r.comparison:<34} estimate {r.estimate:6.2f}  weight {r.weight:.3f}")
print(f"[bacon] sum of weights = {BACON.weight.sum():.3f}, weighted sum = "
      f"{(BACON.estimate * BACON.weight).sum():.3f} (two-way fixed effects: {stag_twfe:.3f})")


def fig_staggered():
    g = STAG.groupby(["t", "cohort"])["y"].mean().unstack()
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.5), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axes[0]
    for cohort, col in [("never", GREY), ("late", LIGHT), ("early", ACCENT)]:
        ax.plot(g.index, g[cohort], "-o", color=col, ms=4)
    ax.text(10.2, g["early"].iloc[-1], "early\n(from 3)", color=ACCENT, va="center")
    ax.text(10.2, g["late"].iloc[-1] + 0.6, "late\n(from 8)", color="#6F86C2", va="center")
    ax.text(10.2, g["never"].iloc[-1] - 0.8, "never", color=GREY, va="center")
    ax.axvline(2.5, color=ACCENT, lw=1, ls=":")
    ax.axvline(7.5, color="#6F86C2", lw=1, ls=":")
    ax.set_xlim(0.7, 12.2)
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("period")
    ax.set_ylabel("mean outcome")
    ax.set_title("The effect grows after adoption")
    ax = axes[1]
    names = ["true average\neffect", "two-way fixed\neffects", "not-yet-treated\ncontrols"]
    vals = [stag_true, stag_twfe, stag_clean]
    ax.bar(names, vals, color=[GREEN, ORANGE, ACCENT], width=0.6)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.1, f"{v:.2f}", ha="center", fontweight="bold")
    ax.set_ylim(0, max(vals) * 1.22)
    ax.tick_params(axis="x", labelsize=10)
    ax.set_title("Three numbers for one policy")
    save(fig, "cha15_staggered.png")


# ------------------------------------------------------------------
# 6. Synthetic control: one treated region, 20 donors, 12 years before and
#    8 years after a tax on sugary drinks. The true effect falls by 1 litre
#    per person each year.
# ------------------------------------------------------------------
def make_regions(rng, J=20, T0=12, T1=8):
    T = T0 + T1
    t = np.arange(1, T + 1)
    f1 = 0.9 * t                                             # a common upward trend
    f2 = 6 * np.sin(t / 3.0)                                 # a common cycle
    mu = rng.uniform(0, 1, (J + 1, 2))                       # how strongly each region follows them
    mu[0] = [0.85, 0.2]                                      # region 0 is the treated one
    y = 90 + mu[:, [0]] * f1 + mu[:, [1]] * f2 + rng.normal(0, 0.6, (J + 1, T))
    effect = np.where(t > T0, -(t - T0) * 1.0, 0.0)
    y[0] += effect
    return t, y, effect, T0


def sc_weights(y_treated_pre, y_donors_pre):
    """Weights that are non-negative, sum to one, and make the weighted donors
    follow the treated unit before treatment as closely as possible."""
    J = y_donors_pre.shape[0]
    loss = lambda w: ((y_treated_pre - w @ y_donors_pre) ** 2).sum()
    cons = {"type": "eq", "fun": lambda w: w.sum() - 1}
    res = minimize(loss, np.full(J, 1 / J), method="SLSQP",
                   bounds=[(0, 1)] * J, constraints=cons)
    return res.x


SC_T, SC_Y, SC_EFF, SC_T0 = make_regions(np.random.default_rng(2024))
SC_W = sc_weights(SC_Y[0, :SC_T0], SC_Y[1:, :SC_T0])
SC_SYN = SC_W @ SC_Y[1:]
SC_AVG = SC_Y[1:].mean(0)
SC_GAP = SC_Y[0] - SC_SYN
rmse = lambda a: float(np.sqrt((a ** 2).mean()))
print(f"[synth] donors with weight above 0.01: {(SC_W > 0.01).sum()} of {len(SC_W)}; "
      f"largest weights: {np.round(np.sort(SC_W)[::-1][:4], 2)}")
print(f"[synth] pre-period RMSE: synthetic {rmse(SC_GAP[:SC_T0]):.2f}, "
      f"plain donor average {rmse((SC_Y[0] - SC_AVG)[:SC_T0]):.2f}")
print(f"[synth] gap in the last year: synthetic {SC_GAP[-1]:.2f}, donor average "
      f"{(SC_Y[0] - SC_AVG)[-1]:.2f}, truth {SC_EFF[-1]:.1f}")
print(f"[synth] mean gap after the tax: synthetic {SC_GAP[SC_T0:].mean():.2f}, donor average "
      f"{(SC_Y[0] - SC_AVG)[SC_T0:].mean():.2f}, truth {SC_EFF[SC_T0:].mean():.2f}")


def fig_synth():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.5))
    ax = axes[0]
    ax.plot(SC_T, SC_AVG, color=GREY, lw=1.8)
    ax.plot(SC_T, SC_SYN, "--", color=ORANGE)
    ax.plot(SC_T, SC_Y[0], color=ACCENT)
    ax.axvline(SC_T0 + 0.5, color="k", lw=1, ls=":")
    ax.text(20.3, SC_Y[0, -1] - 1.2, "treated region", color=ACCENT, va="center")
    ax.text(20.3, SC_SYN[-1], "synthetic region", color=ORANGE, va="center")
    ax.text(20.3, SC_AVG[-1] + 1.0, "plain average\nof 20 donors", color=GREY, va="center")
    ax.set_xlim(0.5, 27.5)
    ax.set_xticks([1, 4, 8, 12, 16, 20])
    ax.set_xlabel("year")
    ax.set_ylabel("litres per person")
    ax.set_title("Paths before and after the tax")
    ax = axes[1]
    ax.axhline(0, color="k", lw=1)
    ax.axvline(SC_T0 + 0.5, color="k", lw=1, ls=":")
    ax.plot(SC_T, SC_EFF, "--", color=GREEN, lw=2)
    ax.plot(SC_T, SC_GAP, "-o", color=ACCENT, ms=4)
    ax.text(13.2, -7.2, "true effect", color=GREEN)
    ax.text(3.0, -2.6, "gap: treated minus\nsynthetic", color=ACCENT)
    ax.set_xticks([1, 4, 8, 12, 16, 20])
    ax.set_xlabel("year")
    ax.set_title("Estimated effect, year by year")
    save(fig, "cha15_synth.png")


def placebo_gaps():
    """Pretend that each donor was treated and build its synthetic control
    from the other donors. The real treated region stays out of every donor pool."""
    donors = SC_Y[1:]
    gaps = []
    for j in range(donors.shape[0]):
        others = np.delete(donors, j, axis=0)
        w = sc_weights(donors[j, :SC_T0], others[:, :SC_T0])
        gaps.append(donors[j] - w @ others)
    return np.array(gaps)


PL_GAPS = placebo_gaps()
ratio = lambda g: rmse(g[SC_T0:]) / rmse(g[:SC_T0])
r_treated = ratio(SC_GAP)
r_placebo = np.array([ratio(g) for g in PL_GAPS])
rank = 1 + int((r_placebo >= r_treated).sum())
print(f"[synth-placebo] post/pre RMSE ratio: treated {r_treated:.1f}, largest placebo "
      f"{r_placebo.max():.1f}; rank {rank} of {len(r_placebo) + 1}, p = {rank / (len(r_placebo) + 1):.3f}")


def fig_synth_placebo():
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    for g in PL_GAPS:
        ax.plot(SC_T, g, color=GREY, lw=1, alpha=0.6)
    ax.plot(SC_T, SC_GAP, color=ACCENT, lw=2.6)
    ax.axhline(0, color="k", lw=1)
    ax.axvline(SC_T0 + 0.5, color="k", lw=1, ls=":")
    ax.text(20.3, SC_GAP[-1], "treated region", color=ACCENT, va="center", fontweight="bold")
    ax.text(20.3, 1.2, "20 placebo regions\n(no tax)", color=GREY, va="center")
    ax.set_xlim(0.5, 26)
    ax.set_xticks([1, 4, 8, 12, 16, 20])
    ax.set_xlabel("year")
    ax.set_ylabel("gap to own synthetic control")
    ax.set_title("Placebo test: the same method applied to every donor")
    save(fig, "cha15_synth_placebo.png")


# ------------------------------------------------------------------
# 7. Levels or logs: trends that are parallel on one scale are not parallel on
#    the other (a numerical example, no randomness).
# ------------------------------------------------------------------
LL = dict(c0=100.0, c1=110.0, t0=200.0, t1=210.0)
ll_levels = (LL["t1"] - LL["t0"]) - (LL["c1"] - LL["c0"])
ll_logs = (np.log(LL["t1"]) - np.log(LL["t0"])) - (np.log(LL["c1"]) - np.log(LL["c0"]))
print(f"[logs] DiD in levels = {ll_levels:.1f}, DiD in logs = {ll_logs:.4f} "
      f"(growth {100 * (LL['t1'] / LL['t0'] - 1):.0f}% against {100 * (LL['c1'] / LL['c0'] - 1):.0f}%)")


def fig_levels_logs():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.2))
    for ax, f, title, lab in [(axes[0], lambda v: v, "Levels: parallel", "outcome"),
                              (axes[1], np.log, "Logs: not parallel", "log of the outcome")]:
        ax.plot([0, 1], [f(LL["c0"]), f(LL["c1"])], "-o", color=GREY)
        ax.plot([0, 1], [f(LL["t0"]), f(LL["t1"])], "-o", color=ACCENT)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["before", "after"])
        ax.set_xlim(-0.25, 1.25)
        ax.set_ylabel(lab)
        ax.set_title(title)
    axes[0].text(0.5, 162, "+10 in both groups", ha="center")
    axes[1].text(0.5, 5.0, "treated +5%, control +10%", ha="center")
    axes[0].text(0.02, 190, "treated", color=ACCENT)
    axes[0].text(0.02, 117, "control", color=GREY)
    save(fig, "cha15_levels_logs.png")


# ------------------------------------------------------------------
# 8. How often does a test of the leads detect a trend gap?
#    The design of the running example, no policy effect, and a trend gap of
#    0.1 to 0.4 points per year. The gap biases the DiD estimate by five times
#    its size, because the two periods are five years apart on average.
# ------------------------------------------------------------------
def pretest_power(trend_gap, reps=2000, N=40, T=10, rho=0.7, sd=1.2):
    rng = np.random.default_rng(2024)
    e = np.empty((reps, N, T))
    e[:, :, 0] = rng.normal(0, sd, (reps, N))
    for t in range(1, T):
        e[:, :, t] = rho * e[:, :, t - 1] + rng.normal(0, sd * np.sqrt(1 - rho ** 2), (reps, N))
    treat = np.arange(N) < N // 2
    y = e + trend_gap * treat[None, :, None] * np.arange(T)   # state and year effects cancel below
    d = y[:, :, 0:4] - y[:, :, [4]]                           # 2010-2013 minus the reference year 2014
    dT, dC = d[:, treat], d[:, ~treat]
    lead = dT.mean(1) - dC.mean(1)                            # the four lead coefficients
    nT, nC, k = int(treat.sum()), int((~treat).sum()), 4
    cT, cC = dT - dT.mean(1, keepdims=True), dC - dC.mean(1, keepdims=True)
    S = (np.einsum("rij,rik->rjk", cT, cT) + np.einsum("rij,rik->rjk", cC, cC)) / (nT + nC - 2)
    V = S * (1 / nT + 1 / nC)
    T2 = np.einsum("rj,rj->r", lead, np.linalg.solve(V, lead[..., None])[..., 0])
    F = (nT + nC - k - 1) / ((nT + nC - 2) * k) * T2          # Hotelling's two-sample test
    reject = F > stats.f.ppf(0.95, k, nT + nC - k - 1)
    did = ((y[:, treat, 5:].mean((1, 2)) - y[:, treat, :5].mean((1, 2)))
           - (y[:, ~treat, 5:].mean((1, 2)) - y[:, ~treat, :5].mean((1, 2))))
    return reject.mean(), did.mean()


GAPS = [0.0, 0.1, 0.2, 0.3, 0.4]
PRETEST = np.array([pretest_power(g) for g in GAPS])
for g, (r, b) in zip(GAPS, PRETEST):
    print(f"[pretest] trend gap {g:.1f} per year: detected in {100 * r:.0f}% of 2000 panels, "
          f"mean DiD estimate {b:.2f} (true effect 0)")


def fig_pretest_power():
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    x = np.arange(1, len(GAPS))
    ax.bar(x, 100 * PRETEST[1:, 0], color=ACCENT, width=0.55)
    for i, (r, b) in zip(x, PRETEST[1:]):
        ax.text(i, 100 * r + 2, f"{100 * r:.0f}%", ha="center", fontweight="bold")
        ax.text(i, -17, f"bias of the DiD\nestimate: {b:.1f}", ha="center", va="top", color=ORANGE,
                fontsize=10)
    ax.axhline(5, color="k", lw=1, ls="--")
    ax.text(4.42, 7, "5%: rate with\nno trend gap", fontsize=10, va="bottom")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{g:.1f} per year" for g in GAPS[1:]])
    ax.set_xlim(0.5, 5.3)
    ax.set_ylim(0, 100)
    ax.set_xlabel("trend gap between treated and control states", labelpad=34)
    ax.set_ylabel("panels in which the\ntest detects the gap (%)")
    ax.set_title("A joint test of the four leads often misses a trend")
    save(fig, "cha15_pretest_power.png")


if __name__ == "__main__":
    fig_card_krueger()
    fig_panel_means()
    fig_three_estimators()
    fig_event_study()
    fig_pretrend_fail()
    fig_fixed_effects()
    fig_placebo_laws()
    fig_staggered()
    fig_synth()
    fig_synth_placebo()
    fig_levels_logs()
    fig_pretest_power()
