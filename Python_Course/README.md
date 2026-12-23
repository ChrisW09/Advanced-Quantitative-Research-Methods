# Python for Data Science

A separate, self-contained **beginner Python course** — not part of the
Advanced Quantitative Research Methods (ISLP) course this repository otherwise
holds, and with no prerequisites in common.

Every notebook exists in **two versions** with the same file name:

| | 🎓 [`teaching/`](./teaching/) | 📘 [`self_study/`](./self_study/) |
|---|---|---|
| **For** | presenting in front of the class | revision and practice at home |
| **Text** | short: one idea per cell | full explanations |
| **Visuals** | a diagram or chart for every main idea | the same diagrams, next to the explanations |
| **Exercises** | small ones in between, at least every 15 minutes | small tasks in between, a quiz, a large graded practice set at the end, and four mixed reviews |
| **Solutions** | collapsed below each exercise, with their output | collapsed below each exercise, with their output and the reasoning |

Both versions have two tracks: a 90-minute **introduction** (five notebooks and a
bonus) and an **advanced** track (fifteen notebooks, from Python basics to a first
neural network).

## 🐣 Introduction

| # | Notebook | 🎓 Teaching | 📘 Self-study |
|:--:|---|---|---|
| 1 | **Welcome to Python** — notebooks, variables, data types, arithmetic, f-strings | [16 min](./teaching/01_introduction/01_welcome_to_python.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/01_welcome_to_python.ipynb) | [16 exercises](./self_study/01_introduction/01_welcome_to_python.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/01_welcome_to_python.ipynb) |
| 2 | **Data Structures** — lists, tuples, dictionaries, a list of dictionaries as a table | [17 min](./teaching/01_introduction/02_data_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/02_data_structures.ipynb) | [16 exercises](./self_study/01_introduction/02_data_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/02_data_structures.ipynb) |
| 3 | **Control Flow** — comparisons, `if / elif / else`, `for`, `while`, running totals | [15 min](./teaching/01_introduction/03_control_flow.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/03_control_flow.ipynb) | [18 exercises](./self_study/01_introduction/03_control_flow.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/03_control_flow.ipynb) |
| 4 | **Functions** — `def`, parameters, `return` vs `print`, default values | [16 min](./teaching/01_introduction/04_functions.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/04_functions.ipynb) | [16 exercises](./self_study/01_introduction/04_functions.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/04_functions.ipynb) |
| 5 | **First Steps with Pandas** — load, inspect, filter, compute, group, first chart | [21 min](./teaching/01_introduction/05_pandas_intro.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/05_pandas_intro.ipynb) | [19 exercises](./self_study/01_introduction/05_pandas_intro.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/05_pandas_intro.ipynb) |
| ✨ | **A First Look at Seaborn *(bonus)*** — charts from column names, `hue=`, what a bar averages | [10 min](./teaching/01_introduction/06_seaborn_intro.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/06_seaborn_intro.ipynb) | [13 exercises](./self_study/01_introduction/06_seaborn_intro.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/06_seaborn_intro.ipynb) |

## 🚀 Advanced track

| # | Notebook | 🎓 Teaching | 📘 Self-study |
|:--:|---|---|---|
| 1 | **Python Basics** — types, conversion pitfalls, rounding, float precision, strings | [45 min](./teaching/02_advanced/01_python_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/01_python_basics.ipynb) | [23 exercises](./self_study/02_advanced/01_python_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/01_python_basics.ipynb) |
| 2 | **Control Structures** — loops in depth, convergence, `break`/`continue`, `try`/`except` | [45 min](./teaching/02_advanced/02_control_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/02_control_structures.ipynb) | [23 exercises](./self_study/02_advanced/02_control_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/02_control_structures.ipynb) |
| 3 | **Lists and Sequences** — slicing, comprehensions, `zip`, tuples, aliasing | [45 min](./teaching/02_advanced/03_lists_data_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/03_lists_data_structures.ipynb) | [22 exercises](./self_study/02_advanced/03_lists_data_structures.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/03_lists_data_structures.ipynb) |
| 4 | **Dictionaries and Nested Data** — nested structures, counting, grouping, JSON | [45 min](./teaching/02_advanced/04_dictionaries_advanced.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/04_dictionaries_advanced.ipynb) | [21 exercises](./self_study/02_advanced/04_dictionaries_advanced.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/04_dictionaries_advanced.ipynb) |
| 5 | **Functions and Modules** — defaults, `*args`/`**kwargs`, scope, lambdas, imports | [45 min](./teaching/02_advanced/05_functions_and_modules.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/05_functions_and_modules.ipynb) | [22 exercises](./self_study/02_advanced/05_functions_and_modules.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/05_functions_and_modules.ipynb) |
| 6 | **NumPy Fundamentals** — arrays, vectorisation, masks, broadcasting, axes | [45 min](./teaching/02_advanced/06_numpy_fundamentals.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/06_numpy_fundamentals.ipynb) | [24 exercises](./self_study/02_advanced/06_numpy_fundamentals.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/06_numpy_fundamentals.ipynb) |
| 7 | **Pandas Essentials** — `loc`/`iloc`, boolean masks, new columns, `groupby` | [45 min](./teaching/02_advanced/07_pandas_essentials.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/07_pandas_essentials.ipynb) | [22 exercises](./self_study/02_advanced/07_pandas_essentials.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/07_pandas_essentials.ipynb) |
| 8 | **Data Cleaning and Preprocessing** — missing values, dtypes, duplicates, outliers, scaling, encoding | [45 min](./teaching/02_advanced/08_data_cleaning_preprocessing.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/08_data_cleaning_preprocessing.ipynb) | [22 exercises](./self_study/02_advanced/08_data_cleaning_preprocessing.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/08_data_cleaning_preprocessing.ipynb) |
| 9 | **Visualisation with Matplotlib** — Figure and Axes, choosing a chart, subplots, misleading charts | [45 min](./teaching/02_advanced/09_visualization_matplotlib.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/09_visualization_matplotlib.ipynb) | [22 exercises](./self_study/02_advanced/09_visualization_matplotlib.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/09_visualization_matplotlib.ipynb) |
| 10 | **Visualisation with Seaborn** — long data, distributions, categories, facets, heatmaps | [45 min](./teaching/02_advanced/10_visualization_seaborn.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/10_visualization_seaborn.ipynb) | [23 exercises](./self_study/02_advanced/10_visualization_seaborn.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/10_visualization_seaborn.ipynb) |
| 11 | **Exploratory Data Analysis** — an EDA workflow on real data, correlation and its limits | [45 min](./teaching/02_advanced/11_exploratory_data_analysis.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/11_exploratory_data_analysis.ipynb) | [22 exercises](./self_study/02_advanced/11_exploratory_data_analysis.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/11_exploratory_data_analysis.ipynb) |
| 12 | **Machine Learning Basics** — features and target, train/test, evaluation, overfitting | [45 min](./teaching/02_advanced/12_machine_learning_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/12_machine_learning_basics.ipynb) | [22 exercises](./self_study/02_advanced/12_machine_learning_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/12_machine_learning_basics.ipynb) |
| 13 | **The Scikit-Learn Workflow** — pipelines, leakage, cross-validation, tuning | [45 min](./teaching/02_advanced/13_scikit_learn_workflow.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/13_scikit_learn_workflow.ipynb) | [23 exercises](./self_study/02_advanced/13_scikit_learn_workflow.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/13_scikit_learn_workflow.ipynb) |
| 14 | **PyTorch Basics** — tensors, autograd, a small neural network, the training loop | [45 min](./teaching/02_advanced/14_pytorch_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/14_pytorch_basics.ipynb) | [22 exercises](./self_study/02_advanced/14_pytorch_basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/14_pytorch_basics.ipynb) |
| 15 | **Capstone Project** — a venue decision from weather data, from brief to recommendation | [60 min](./teaching/02_advanced/15_capstone_project.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/15_capstone_project.ipynb) | [21 exercises](./self_study/02_advanced/15_capstone_project.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/15_capstone_project.ipynb) |

## 🔁 Mixed reviews

Exercises across several notebooks, without a hint which topic is needed: for revision
before an exam. They exist only in the self-study version.

| Notebook | When | Covers | Time | Exercises | |
|---|---|---|---|:--:|---|
| [Review 1 · The introduction](./self_study/03_review/01_introduction.ipynb) | after the introduction | introduction 1 to 5 | ~2 h | 15 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/01_introduction.ipynb) |
| [Review 2 · Python core](./self_study/03_review/02_python_core.ipynb) | after advanced notebook 5 | advanced 1 to 5 | ~2.5 h | 14 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/02_python_core.ipynb) |
| [Review 3 · Data and charts](./self_study/03_review/03_data_and_charts.ipynb) | after advanced notebook 11 | advanced 6 to 11 | ~3 h | 15 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/03_data_and_charts.ipynb) |
| [Review 4 · Machine learning](./self_study/03_review/04_machine_learning.ipynb) | after advanced notebook 15 | advanced 12 to 15 | ~3 h | 13 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/04_machine_learning.ipynb) |

## ☁️ Working in Google Colab

Every notebook runs in Colab without installation or local files. (Only self-study
notebook 13 downloads one public data set.) Click a badge above, or the badge in the
first cell of a notebook. Colab opens it read-only from GitHub: use **File → Save a
copy in Drive** once to keep your edits, then **Runtime → Run all**. The links between
the notebooks open the next one in Colab, also from a saved copy.

## 🛠️ Changing the notebooks

Edit the notebooks directly, in Jupyter, VS Code or Colab. Two small tools help:

```bash
make python-course                                        # run every notebook and every solution
python3 Python_Course/tools/check_course.py --write FILE  # refresh all outputs of a notebook
python3 Python_Course/tools/embed_figures.py              # redraw the diagrams after a change
```

- **The check** runs all notebooks from top to bottom, and also every solution
  inside the collapsed blocks, at the place where a student would try it. It
  reports errors, solutions that print something else than they state, solutions that
  would break a later cell when a student types them in, and links to notebooks that do
  not exist.
- **With `--write`** it stores fresh outputs in the notebooks you name: below the code
  cells, and below the solutions. Use it after you have changed code or a solution.
- **The diagrams** are drawn by the scripts in
  [`tools/figures/`](./tools/figures/), one file per notebook. They are stored
  inside the notebooks, because Colab opens a notebook without the files around it.

## Source

Based on
[BridgingAISocietySummerSchools/Python-for-Data-Science-Workshop](https://github.com/BridgingAISocietySummerSchools/Python-for-Data-Science-Workshop)
at commit `94930a6`, part of the
[Bridging AI & Society Summer Schools](https://bridgingaiandsociety.org), licensed
under the MIT License (see [`LICENSE`](./LICENSE)) — copyright the Python Data
Science Course authors.

The self-study notebooks extend the original ones. The teaching notebooks, the
diagrams, the quizzes and the practice sets were added in this repository, so the
upstream repository does not contain them.
