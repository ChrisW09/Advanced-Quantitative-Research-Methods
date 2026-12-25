# Advanced modules

Sixteen optional modules. Eleven extend the taught course beyond ISLP: causal
inference from experiments (A1) and from observational data (A10), the
econometrics track that continues from A1 (A13–A16: regression and causality,
instrumental variables, difference-in-differences and panel data, regression
discontinuity), model explanation, distribution-free uncertainty, the
GLM/spline machinery behind Chapters 4 and 7, time series and forecasting
(A11), and Bayesian inference (A12). Five are ISLP chapters lifted out of the
taught sequence: support vector machines (Ch 9), deep learning (Ch 10),
survival analysis (Ch 11), unsupervised learning (Ch 12) and multiple testing
(Ch 13).
Each module is a full Beamer
deck in the course's house style — same box grammar, every exercise followed
immediately by its worked solution, closing summary block, optional appendix —
paired with a companion Jupyter notebook whose numbers match the slides
seed-for-seed. They are **not** part of the taught plan, but two are
**exam-relevant**: the final mock exam is weighted toward modules A7 and A9,
and Short Exam E carries a multiple-testing problem drawn from A7.

| Module | Title | What it covers | Deck | Exercises | Notebook |
|---|---|---|---|---|---|
| A1 | Randomised Controlled Trials | Potential outcomes, selection-bias decomposition, randomisation, regression adjustment (HC2), power/MDE, ITT vs per-protocol, peeking | 77 pages | 6 + 2 extended | `advanced_01_rcts_lab.ipynb` |
| A2 | Explainable AI with Shapley Values | Cooperative games, the Shapley axioms, exact enumeration vs Monte-Carlo, waterfalls, global importance, correlated-feature and retrain pitfalls | 82 pages | 6 + 2 extended | `advanced_02_shapley_lab.ipynb` |
| A3 | Conformal Prediction | Exchangeability, split conformal, the finite-sample quantile, marginal vs conditional coverage, CQR, prediction sets, the OLS stress test | 79 pages | 6 + 2 extended | `advanced_03_conformal_lab.ipynb` |
| A4 | GLMs and Splines | Exponential family, Poisson regression on `Bikeshare`, deviance/LRT/AIC, overdispersion (quasi-Poisson, NB), penalized splines and edf, a count GAM | 94 pages | 7 + 2 extended | `advanced_04_glms_splines_lab.ipynb` |
| A5 | Support Vector Machines *(ISLP Ch 9)* | Maximal-margin classifier, the soft margin and the cost *C*, the support-vector classifier, polynomial and radial kernels, tuning by CV | 94 pages | 7 + 3 | `advanced_05_svm_lab.ipynb` |
| A6 | Survival Analysis *(ISLP Ch 11)* | Censoring, the survival and hazard functions, Kaplan–Meier, the log-rank test, Cox proportional hazards | 96 pages | 7 + 3 | `advanced_06_survival_lab.ipynb` |
| A7 | Multiple Testing *(ISLP Ch 13)* | Why naive testing fails at scale, FWER, Bonferroni and Holm, the false discovery rate, Benjamini–Hochberg, *p*-hacking | 75 pages | 5 + 3 | `advanced_07_multiple_testing_lab.ipynb` |
| A8 | Unsupervised Learning *(ISLP Ch 12)* | No test error to validate against, PCA (loadings, scores, PVE, biplot), scaling, *K*-means and its local optima, dendrograms, linkage and dissimilarity, clusters in pure noise | 102 pages | 6 + 3 | `advanced_08_unsupervised_lab.ipynb` |
| A9 | Deep Learning *(ISLP Ch 10)* | The MLP as adaptive basis functions, activations, training as gradient descent on a loss, epochs and early stopping, dropout and weight decay, when a boosted tree still wins | 93 pages | 6 + 3 | `advanced_09_deep_learning_lab.ipynb` |
| A10 | Causal Inference from Observational Data | Confounders/mediators/colliders, omitted-variable bias (γδ), regression adjustment, stratification, propensity-score matching, difference-in-differences, instrumental variables (Wald) | 58 pages | 5 + 2 extended | *(in preparation — `make_figures.py` is the lab)* |
| A11 | Time Series and Forecasting | Stationarity, the ACF by hand and in code, AR as OLS on lags, baselines (mean, seasonal naive), rolling-origin backtesting vs shuffled-CV leakage, why returns resist forecasting | 55 pages | 5 + 2 extended | *(in preparation — `make_figures.py` is the lab)* |
| A12 | Bayesian Inference | Prior × likelihood ∝ posterior, Beta–binomial updating, credible intervals, precision-weighted shrinkage, ridge as MAP (λ = σ²/τ²), Metropolis from scratch, a Bayesian A/B decision | 53 pages | 4 + 2 extended | *(in preparation — `make_figures.py` is the lab)* |
| A13 | Regression and Causality *(MHE Ch 3 and 8)* | The conditional expectation function, the conditional independence assumption, omitted-variable bias, regression anatomy, good and bad controls, robust and clustered standard errors, the Moulton factor | 94 pages | 6 + 2 extended | `advanced_13_regression_causality_lab.ipynb` |
| A14 | Instrumental Variables *(MHE Ch 4)* | Endogeneity, the three conditions for an instrument, the Wald estimator, two-stage least squares, compliers and the LATE, weak instruments and the first-stage *F*, how to argue for exclusion | 94 pages | 6 + 2 extended | `advanced_14_instrumental_variables_lab.ipynb` |
| A15 | Difference-in-Differences and Panel Data *(MHE Ch 5)* | The 2×2 comparison of Card and Krueger, DiD as a regression, parallel trends and the event study, unit and time fixed effects, clustering in panels, staggered adoption, synthetic control | 96 pages | 6 + 2 extended | `advanced_15_did_panel_lab.ipynb` |
| A16 | Regression Discontinuity *(MHE Ch 6)* | The sharp design and the continuity assumption, the RD plot, local linear regression with kernel weights, the choice of the bandwidth, density, covariate and placebo checks, the fuzzy design as an instrument | 91 pages | 6 + 2 extended | `advanced_16_regression_discontinuity_lab.ipynb` |

## The econometrics track

Five modules form a track on causal inference as it is taught in applied
econometrics. They follow Angrist and Pischke (2009), *Mostly Harmless
Econometrics* (MHE), chapter by chapter:

| Step | Module | The source of the comparison | MHE |
|:--:|---|---|:--:|
| 1 | A1 Randomised Controlled Trials | The researcher assigns the treatment at random | Ch 2 |
| 2 | A13 Regression and Causality | Controls for the confounders that were measured | Ch 3 and 8 |
| 3 | A14 Instrumental Variables | A variable that changes the treatment and has no other path to the outcome | Ch 4 |
| 4 | A15 Difference-in-Differences and Panel Data | Changes over time in a treated group and in a control group | Ch 5 |
| 5 | A16 Regression Discontinuity | A rule that assigns the treatment at a cutoff | Ch 6 |

Each module is planned as one session of 180 minutes, so the track is a block of
five sessions. A10 covers the same designs in one session and can replace the
track when time is short. Modules A13 to A16 share one notation (*D* for the
treatment, *Y* for the outcome, τ for the causal effect), and each opens with
the same map of the track. Each one shows its method on published studies (the
schooling regressions of MHE, the draft lottery and quarter of birth, the New
Jersey minimum wage, the minimum legal drinking age, close elections and class
size), on a simulation in which the true effect is known, and in Python. A16
closes with a table that compares the five designs.

## Prerequisites, and a suggested reading order

Each module assumes the course chapters it extends:

- **A1** — Ch 0 (standard errors, tests), Ch 3 (regression), Ch 5 (simulation), A7 (multiple testing).
- **A2** — Ch 0b (counting, 2ᵖ), Ch 8 (boosting, variable importance), A9 (black-box models).
- **A3** — Ch 3 (prediction intervals), Ch 5 (train/validation splits).
- **A4** — Ch 3 (linear regression), Ch 4 (logistic regression), Ch 5–6 (CV, AIC), Ch 7 (splines, GAMs).
- **A5** — Ch 4 (classification, ROC/AUC), Ch 5 (cross-validation).
- **A6** — Ch 0 (distributions, tests), Ch 3 (regression), Ch 4 (logistic regression).
- **A7** — Ch 0 (hypothesis testing, *p*-values), Ch 5 (resampling).
- **A8** — Ch 2 (what a test error buys you), Ch 5 (resampling, stability).
- **A9** — Ch 3 (least squares, the linear predictor), Ch 5 (validation, overfitting).
- **A10** — Ch 3 (regression, omitted variables), Ch 4 (logistic → propensity scores), Ch 5 (simulation), A1 (potential outcomes).
- **A11** — Ch 3 (OLS on lagged copies), Ch 4 (`Weekly`), Ch 5 (evaluation, leakage).
- **A12** — Ch 0 (intervals, tests), Ch 3–4 (the likelihood), Ch 6 (ridge, shrinkage).
- **A13** — Ch 3 (multiple regression, standard errors, *t*-tests), A1 (potential outcomes, selection bias).
- **A14** — Ch 3 (standard errors, confidence intervals), A1 (non-compliance, intention to treat), A13 (omitted-variable bias, controls).
- **A15** — Ch 3 (dummy variables, interactions), A1 (potential outcomes), A13 (regression anatomy, clustered standard errors).
- **A16** — Ch 2 (bias–variance trade-off), Ch 3 (interactions), A1 (potential outcomes), A13 (robust standard errors), A14 (for the fuzzy design only).

The numbering is a grouping (A1–A4 and A10–A16 extend the course, A5–A9 are
lifted ISLP chapters), **not** a reading order. Three constraints and one
priority determine a sensible sequence:

1. **A7 and A9 first** — they are the exam-relevant pair (assigned as
   self-study after the Chapter 8 session), and they unlock A1 and A2.
2. **A7 before A1**, **A9 before A2**, **A1 before A10**, and the econometrics
   track in its order **A1, A13, A14, A15, A16** — the only inter-module
   dependencies. Within the track, A15 needs only A1 and A13.
3. Everything else — A3, A4, A5, A6, A8, A11, A12 — stands alone on the taught
   chapters and can be read in any order; folder order works.

## Layout

Each module is one self-contained folder holding its deck and its lab together,
the same shape as a chapter folder in [`Chapters/`](../):

```text
Advanced/
├── advanced_0N_topic/
│   ├── advanced_0N_topic.tex        # source (course preamble, self-contained)
│   ├── advanced_0N_topic.pdf        # compiled deck (committed)
│   ├── advanced_0N_topic_lab.ipynb  # companion lab, stored outputs, Colab-ready
│   ├── images/                      # matplotlib figures used by the deck
│   └── make_figures.py              # regenerates every figure from the course data
├── STYLE_DECK.md                    # the house style, distilled (for new modules)
└── STYLE_NOTEBOOK.md
```

## Running a notebook

Every notebook opens with a Colab badge — one click, nothing to install; the
setup cell resolves data via the `ISLP` package, the book's site, or the
bundled `ALL CSV FILES - 2nd Edition/` folder, exactly like the course labs.
Locally: run it from inside its own module folder so the relative CSV path
resolves.
No packages beyond the course `requirements.txt` are needed — Shapley values,
conformal prediction, the P-splines, propensity matching, the ACF/AR machinery
and the Metropolis sampler are implemented from scratch on purpose (`shap`,
`MAPIE`, `linearmodels`, `statsmodels.tsa` and `PyMC` are named on the slides
as the production tools). A10–A12 do not have companion notebooks yet: their
`make_figures.py` doubles as the lab and reproduces every number on the
slides.

The notebooks of the econometrics track (A13–A16) run on `numpy`, `pandas`,
`scipy`, `matplotlib` and `statsmodels` alone. Two-stage least squares, the
within transformation, the synthetic control weights and the local linear
regression are written out in a few lines each. The packages that applied
researchers use (`linearmodels`, `pyfixest`, `rdrobust`, `differences`) are
named on an "In practice" slide and in one markdown cell. Where output is shown
(`linearmodels`, `rdrobust`), it was produced with the package on the data of
the module. These packages are not installed by `requirements.txt`.

## Rebuilding a deck

```bash
cd Chapters/Advanced/advanced_01_rcts
python3 make_figures.py     # regenerate images/ from the course datasets
pdflatex advanced_01_rcts.tex
pdflatex advanced_01_rcts.tex   # second pass for the navigation bar
```

Or, from the repository root, `make advanced` rebuilds every advanced deck
whose source changed. Every figure is computed from the bundled datasets or a
seeded simulation (`np.random.default_rng(2024)`) — nothing is sketched — and
every number quoted on a slide is reproduced by the companion notebook.
