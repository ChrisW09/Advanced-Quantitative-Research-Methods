---
myst:
  html_meta:
    description: "Sixteen optional advanced modules extending the course — randomised controlled trials, Shapley-value explanations, conformal prediction, GLMs with penalized splines, support vector machines, survival analysis, multiple testing, unsupervised learning, deep learning, time series, Bayesian inference and an econometrics track on regression, instrumental variables, difference-in-differences and regression discontinuity — each with a full lecture deck, most with a companion notebook."
---

# Advanced modules

{.qrm-lead}
Sixteen optional modules. Eleven take the course beyond ISLP: causal
inference with randomised experiments, explaining black-box models with Shapley
values, distribution-free uncertainty with conformal prediction, the
exponential-family machinery that unifies GLMs and penalized splines, time
series, Bayesian inference, and an econometrics track on regression and
causality, instrumental variables, difference-in-differences and regression
discontinuity. Five more
are ISLP chapters lifted out of the taught sequence — support vector machines
(Ch 9), deep learning (Ch 10), survival analysis (Ch 11), unsupervised
learning (Ch 12) and multiple testing (Ch 13).

:::{container} qrm-chips
[**16** modules]{.qrm-chip}
[**1184** core slides *(+149 optional)*]{.qrm-chip}
[**92 + 37** exercises with solutions]{.qrm-chip}
[**13** companion notebooks]{.qrm-chip}
[optional **self-study**]{.qrm-chip}
:::

Each module is built exactly like a course deck — the same colour-coded callout
boxes, every exercise followed immediately by its worked solution, a closing
summary block and an optional appendix. Thirteen are paired with a companion
notebook whose printed numbers match the slides seed-for-seed
(`np.random.default_rng(2024)`). A10 to A12 are decks without a notebook: their
`make_figures.py` reproduces every number on the slides. The modules sit **outside** the taught plan:
nothing in the course depends on them. Note that the mock exams still carry a
multiple-testing problem, which now draws on module A7, and any
unsupervised-learning question now draws on module A8.

## The modules

| | Module | What it covers | Slides | Deck | Notebook | Colab |
|:--:|---|---|:--:|:--:|:--:|:--:|
| A1 | Randomised Controlled Trials | Potential outcomes, the selection-bias decomposition, why randomisation works, regression adjustment with HC2 errors, power and sample size, ITT vs per-protocol, the peeking problem | 71 (+6) | <a href="slides/advanced_01_rcts.pdf">Open</a> | [Rendered](advanced_labs/advanced_01_rcts_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_01_rcts/advanced_01_rcts_lab.ipynb) |
| A2 | Explainable AI with Shapley Values | Cooperative games and the four axioms, the marginal value function, exact Shapley by enumeration, Monte-Carlo sampling, waterfalls and global importance, the correlated-feature and retrain pitfalls | 74 (+8) | <a href="slides/advanced_02_shapley.pdf">Open</a> | [Rendered](advanced_labs/advanced_02_shapley_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_02_shapley/advanced_02_shapley_lab.ipynb) |
| A3 | Conformal Prediction | Exchangeability, split conformal and the finite-sample quantile, marginal vs conditional coverage, locally weighted scores and CQR, classification prediction sets, the OLS stress test | 72 (+7) | <a href="slides/advanced_03_conformal.pdf">Open</a> | [Rendered](advanced_labs/advanced_03_conformal_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_03_conformal/advanced_03_conformal_lab.ipynb) |
| A4 | GLMs and Splines | The exponential family, Poisson regression on `Bikeshare`, deviance and LRTs, overdispersion (quasi-Poisson, negative binomial), penalized splines and effective df, a count GAM | 86 (+8) | <a href="slides/advanced_04_glms_splines.pdf">Open</a> | [Rendered](advanced_labs/advanced_04_glms_splines_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_04_glms_splines/advanced_04_glms_splines_lab.ipynb) |
| A5 | Support Vector Machines | The maximal-margin classifier, the soft margin and the cost *C*, the support-vector classifier, polynomial and radial kernels, tuning by cross-validation | 84 (+10) | <a href="slides/advanced_05_svm.pdf">Open</a> | [Rendered](advanced_labs/advanced_05_svm_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_05_svm/advanced_05_svm_lab.ipynb) |
| A6 | Survival Analysis | Censoring and why it breaks ordinary regression, the survival and hazard functions, Kaplan–Meier, the log-rank test, Cox proportional hazards | 86 (+10) | <a href="slides/advanced_06_survival.pdf">Open</a> | [Rendered](advanced_labs/advanced_06_survival_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_06_survival/advanced_06_survival_lab.ipynb) |
| A7 | Multiple Testing | Why naive testing fails at scale, FWER, Bonferroni and Holm, the false discovery rate, Benjamini–Hochberg, *p*-hacking | 64 (+11) | <a href="slides/advanced_07_multiple_testing.pdf">Open</a> | [Rendered](advanced_labs/advanced_07_multiple_testing_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_07_multiple_testing/advanced_07_multiple_testing_lab.ipynb) |
| A8 | Unsupervised Learning | No test error to validate against, principal components (loadings, scores, PVE, the biplot), the scaling decision, *K*-means and its local optima, dendrograms, linkage and dissimilarity, clusters in pure noise | 92 (+10) | <a href="slides/advanced_08_unsupervised.pdf">Open</a> | [Rendered](advanced_labs/advanced_08_unsupervised_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_08_unsupervised/advanced_08_unsupervised_lab.ipynb) |
| A9 | Deep Learning | Single-layer networks and activations, MLPs and parameter counts, convolutions and pooling, loss and SGD, regularisation and dropout | 74 (+19) | <a href="slides/advanced_09_deep_learning.pdf">Open</a> | [Rendered](advanced_labs/advanced_09_deep_learning_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_09_deep_learning/advanced_09_deep_learning_lab.ipynb) |
| A10 | Causal Inference from Observational Data | Confounders, mediators and colliders, omitted-variable bias, regression adjustment, propensity-score matching, difference-in-differences and instrumental variables in one session | 54 (+4) | <a href="slides/advanced_10_causal_observational.pdf">Open</a> | — | — |
| A11 | Time Series and Forecasting | Stationarity, the autocorrelation function, AR models as regressions on lags, simple baselines, rolling-origin backtesting | 51 (+4) | <a href="slides/advanced_11_time_series.pdf">Open</a> | — | — |
| A12 | Bayesian Inference | Prior, likelihood and posterior, Beta–binomial updating, credible intervals, shrinkage, ridge as a posterior mode, a Metropolis sampler | 49 (+4) | <a href="slides/advanced_12_bayesian.pdf">Open</a> | — | — |
| A13 | Regression and Causality | The conditional expectation function, the conditional independence assumption, omitted-variable bias, regression anatomy, good and bad controls, robust and clustered standard errors | 83 (+11) | <a href="slides/advanced_13_regression_causality.pdf">Open</a> | [Rendered](advanced_labs/advanced_13_regression_causality_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_13_regression_causality/advanced_13_regression_causality_lab.ipynb) |
| A14 | Instrumental Variables | Endogeneity, the three conditions for an instrument, the Wald estimator, two-stage least squares, compliers and the LATE, weak instruments | 83 (+11) | <a href="slides/advanced_14_instrumental_variables.pdf">Open</a> | [Rendered](advanced_labs/advanced_14_instrumental_variables_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_14_instrumental_variables/advanced_14_instrumental_variables_lab.ipynb) |
| A15 | Difference-in-Differences and Panel Data | The 2×2 comparison, DiD as a regression, parallel trends and the event study, unit and time fixed effects, clustering in panels, staggered adoption, synthetic control | 83 (+13) | <a href="slides/advanced_15_did_panel.pdf">Open</a> | [Rendered](advanced_labs/advanced_15_did_panel_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_15_did_panel/advanced_15_did_panel_lab.ipynb) |
| A16 | Regression Discontinuity | Sharp and fuzzy designs, the continuity assumption, the RD plot, local linear regression, the choice of the bandwidth, density, covariate and placebo checks | 78 (+13) | <a href="slides/advanced_16_regression_discontinuity.pdf">Open</a> | [Rendered](advanced_labs/advanced_16_regression_discontinuity_lab) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Chapters/Advanced/advanced_16_regression_discontinuity/advanced_16_regression_discontinuity_lab.ipynb) |

```{tip}
Everything is implemented **from scratch** — exact Shapley values, split
conformal, P-splines — so the notebooks need nothing beyond the course
environment. The slides name the production tools (`shap`, `MAPIE`, `mgcv`-style
GAM software) once the mechanics are understood.
```

## The econometrics track

Modules A1, A13, A14, A15 and A16 form a track on causal inference as it is
taught in applied econometrics. The track follows Angrist and Pischke (2009),
*Mostly Harmless Econometrics* (MHE), chapter by chapter. Each module is planned
as one session of 180 minutes.

| Step | Module | The source of the comparison | MHE |
|:--:|---|---|:--:|
| 1 | A1 Randomised Controlled Trials | The researcher assigns the treatment at random | Ch 2 |
| 2 | A13 Regression and Causality | Controls for the confounders that were measured | Ch 3 and 8 |
| 3 | A14 Instrumental Variables | A variable that changes the treatment and has no other path to the outcome | Ch 4 |
| 4 | A15 Difference-in-Differences and Panel Data | Changes over time in a treated group and in a control group | Ch 5 |
| 5 | A16 Regression Discontinuity | A rule that assigns the treatment at a cutoff | Ch 6 |

Each module shows its method on published studies, on a simulation in which the
true effect is known, and in Python. The published studies are the schooling
regressions of MHE, the draft lottery and quarter of birth, the New Jersey
minimum wage, the minimum legal drinking age, close elections and class size.
A10 covers the same designs in one session and can replace the track when time
is short. A16 closes with a table that compares the five designs.

```{note}
The notebooks of the track run on `statsmodels`, `scipy` and `pandas`. The
packages that applied researchers use (`linearmodels`, `pyfixest`, `rdrobust`,
`differences`) are named on an "In practice" slide of each deck. They are not
part of the course environment.
```

## What each module assumes

Each module bridges back to the course chapters it extends, and assumes them:

| Module | Builds on |
|:--:|---|
| A1 | Ch 0 (standard errors, tests) · Ch 3 (regression) · Ch 5 (simulation) · A7 (multiple testing — the peeking problem) |
| A2 | Ch 0b (counting and the 2ᵖ cost) · Ch 8 (boosting, variable importance) · A9 (black-box models) |
| A3 | Ch 3 (prediction intervals) · Ch 5 (train/validation splits) |
| A4 | Ch 3–4 (linear and logistic regression) · Ch 5–6 (CV, AIC) · Ch 7 (splines and GAMs) |
| A5 | Ch 4 (classification, ROC/AUC) · Ch 5 (cross-validation) |
| A6 | Ch 0 (distributions, tests) · Ch 3 (regression) · Ch 4 (logistic regression) |
| A7 | Ch 0 (hypothesis testing, *p*-values) · Ch 5 (resampling) |
| A8 | Ch 2 (what a test error buys you) · Ch 5 (resampling and stability) |
| A9 | Ch 3 (least squares, the linear predictor) · Ch 5 (validation, overfitting) |
| A10 | Ch 3 (regression, omitted variables) · Ch 4 (logistic regression) · Ch 5 (simulation) · A1 (potential outcomes) |
| A11 | Ch 3 (regression on lagged values) · Ch 4 (`Weekly`) · Ch 5 (evaluation, leakage) |
| A12 | Ch 0 (intervals, tests) · Ch 3–4 (the likelihood) · Ch 6 (ridge, shrinkage) |
| A13 | Ch 3 (multiple regression, standard errors) · A1 (potential outcomes, selection bias) |
| A14 | Ch 3 (standard errors, confidence intervals) · A1 (non-compliance) · A13 (omitted-variable bias, controls) |
| A15 | Ch 3 (dummy variables, interactions) · A1 (potential outcomes) · A13 (regression anatomy, clustered standard errors) |
| A16 | Ch 2 (bias–variance trade-off) · Ch 3 (interactions) · A1 · A13 (robust standard errors) · A14 (for the fuzzy design) |

## How they are built

The sources live in
[`Chapters/Advanced/`](https://github.com/ChrisW09/Advanced-Quantitative-Research-Methods/tree/main/Chapters/Advanced)
— one folder per deck with its LaTeX source, its `make_figures.py` (every
figure is computed from the course datasets or a seeded simulation) and the
compiled PDF; the notebooks ship with stored outputs and run on Colab with one
click, resolving data exactly like the [course labs](labs.md). From the
repository root, `make advanced` rebuilds any deck whose source changed. The
folder also carries the distilled style guides (`STYLE_DECK.md`,
`STYLE_NOTEBOOK.md`) used to author them — the starting point for adding a
further module.

## All advanced notebooks

```{toctree}
:maxdepth: 1
:glob:

advanced_labs/advanced_*_lab
```

## Where to go next

- [Lecture slides](slides.md) — the ten course decks these modules extend.
- [Lab notebooks](labs.md) — the course labs, built to the same pattern.
- [The course at a glance](course.md) — where the taught plan ends and these begin.
- [Repository layout](repository.md) — where everything lives.
