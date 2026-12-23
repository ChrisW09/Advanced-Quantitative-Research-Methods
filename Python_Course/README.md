<h1 align="center">
  <img src="images/readme_banner.png" width="100%" alt="Python for Data Science: from the first line of code to a first neural network">
</h1>

<p align="center">
  <b>21 topics</b>, each in two versions ·
  <b>105 diagrams</b> ·
  <b>more than 480 exercises</b>, all with solutions ·
  runs in <b>Google Colab</b> without installation
</p>

A complete Python course for beginners. It starts with the first line of code and ends with
a data project and a small neural network. The course stands on its own: you do not need
Advanced Quantitative Research Methods (ISLP), the other course in this repository.

## Two versions of every notebook

| | 🎓 [Teaching](./teaching/) | 📘 [Self-study](./self_study/) |
|---|---|---|
| **For** | presenting in front of the class | revision and practice at home |
| **Text** | short: one idea per cell | full explanations |
| **Pictures** | a diagram or chart for every main idea | the same diagrams, next to the explanations |
| **Exercises** | a small one at least every 15 minutes | small tasks in between, a quiz, a large practice set at the end, four mixed reviews |
| **Solutions** | below each exercise, with their output | below each exercise, with their output and the reasoning |

Both versions use the same file names, so you can switch between them at any point.

## Where to start

| You … | Start here |
|---|---|
| 🐣 have never programmed | [Introduction, notebook 1](./self_study/01_introduction/01_welcome_to_python.ipynb), self-study version |
| 🔁 know some Python already | [Review 1](./self_study/03_review/01_introduction.ipynb): it shows you what to repeat before the [advanced track](#-advanced-track) |
| 📝 have an exam soon | the [mixed reviews](#-mixed-reviews) |
| 🎓 teach the course | the [teaching guide](./teaching/README.md), with a plan for every session |

<p align="center">
  <img src="images/readme_map.png" width="100%" alt="Map of the course: the introduction, then Python core, data and charts, and machine learning. A mixed review follows after each part.">
</p>

## A look inside

<table>
  <tr>
    <td width="50%"><img src="images/intro_02_dict.png" width="100%" alt="A dictionary: every key points to one value"></td>
    <td width="50%"><img src="images/intro_03_for.png" width="100%" alt="A for loop takes one city after the other from a list"></td>
  </tr>
  <tr>
    <td width="50%"><img src="images/adv_07_groupby.png" width="100%" alt="groupby: split a table by city, calculate one mean per city, combine the results"></td>
    <td width="50%"><img src="images/adv_13_kfold.png" width="100%" alt="Cross-validation: five rounds, each with another part of the data for checking"></td>
  </tr>
  <tr>
    <td width="50%"><img src="images/adv_12_fit.png" width="100%" alt="Three models: too simple, good fit, too flexible"></td>
    <td width="50%"><img src="images/adv_13_pipeline.png" width="100%" alt="A pipeline learns from the training rows and uses the same steps for the test rows"></td>
  </tr>
</table>

## 🐣 Introduction

Five short notebooks and a bonus. In class they fill one session of 90 minutes.

| # | Notebook | 🎓 Teaching | 📘 Self-study |
|:--:|---|---|---|
| 1 | **Welcome to Python**<br>notebooks, variables, data types, arithmetic, f-strings | [16 min](./teaching/01_introduction/01_welcome_to_python.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/01_welcome_to_python.ipynb) | [16 exercises](./self_study/01_introduction/01_welcome_to_python.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/01_welcome_to_python.ipynb) |
| 2 | **Data Structures**<br>lists, tuples, dictionaries, a list of dictionaries as a table | [17 min](./teaching/01_introduction/02_data_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/02_data_structures.ipynb) | [16 exercises](./self_study/01_introduction/02_data_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/02_data_structures.ipynb) |
| 3 | **Control Flow**<br>comparisons, `if / elif / else`, `for`, `while`, running totals | [15 min](./teaching/01_introduction/03_control_flow.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/03_control_flow.ipynb) | [18 exercises](./self_study/01_introduction/03_control_flow.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/03_control_flow.ipynb) |
| 4 | **Functions**<br>`def`, parameters, `return` vs `print`, default values | [16 min](./teaching/01_introduction/04_functions.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/04_functions.ipynb) | [16 exercises](./self_study/01_introduction/04_functions.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/04_functions.ipynb) |
| 5 | **First Steps with Pandas**<br>load, inspect, filter, compute, group, first chart | [21 min](./teaching/01_introduction/05_pandas_intro.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/05_pandas_intro.ipynb) | [19 exercises](./self_study/01_introduction/05_pandas_intro.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/05_pandas_intro.ipynb) |
| ✨ | **A First Look at Seaborn** *(bonus)*<br>charts from column names, `hue=`, what a bar averages | [10 min](./teaching/01_introduction/06_seaborn_intro.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/01_introduction/06_seaborn_intro.ipynb) | [13 exercises](./self_study/01_introduction/06_seaborn_intro.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/01_introduction/06_seaborn_intro.ipynb) |

## 🚀 Advanced track

Fifteen notebooks, from types and loops to a complete project.

| # | Notebook | 🎓 Teaching | 📘 Self-study |
|:--:|---|---|---|
| 1 | **Python Basics**<br>types, conversion pitfalls, rounding, float precision, strings | [45 min](./teaching/02_advanced/01_python_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/01_python_basics.ipynb) | [23 exercises](./self_study/02_advanced/01_python_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/01_python_basics.ipynb) |
| 2 | **Control Structures**<br>loops in depth, convergence, `break`/`continue`, `try`/`except` | [45 min](./teaching/02_advanced/02_control_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/02_control_structures.ipynb) | [23 exercises](./self_study/02_advanced/02_control_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/02_control_structures.ipynb) |
| 3 | **Lists and Sequences**<br>slicing, comprehensions, `zip`, tuples, aliasing | [45 min](./teaching/02_advanced/03_lists_data_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/03_lists_data_structures.ipynb) | [22 exercises](./self_study/02_advanced/03_lists_data_structures.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/03_lists_data_structures.ipynb) |
| 4 | **Dictionaries and Nested Data**<br>nested structures, counting, grouping, JSON | [45 min](./teaching/02_advanced/04_dictionaries_advanced.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/04_dictionaries_advanced.ipynb) | [21 exercises](./self_study/02_advanced/04_dictionaries_advanced.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/04_dictionaries_advanced.ipynb) |
| 5 | **Functions and Modules**<br>defaults, `*args`/`**kwargs`, scope, lambdas, imports | [45 min](./teaching/02_advanced/05_functions_and_modules.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/05_functions_and_modules.ipynb) | [22 exercises](./self_study/02_advanced/05_functions_and_modules.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/05_functions_and_modules.ipynb) |
| 6 | **NumPy Fundamentals**<br>arrays, vectorisation, masks, broadcasting, axes | [45 min](./teaching/02_advanced/06_numpy_fundamentals.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/06_numpy_fundamentals.ipynb) | [24 exercises](./self_study/02_advanced/06_numpy_fundamentals.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/06_numpy_fundamentals.ipynb) |
| 7 | **Pandas Essentials**<br>`loc`/`iloc`, boolean masks, new columns, `groupby` | [45 min](./teaching/02_advanced/07_pandas_essentials.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/07_pandas_essentials.ipynb) | [22 exercises](./self_study/02_advanced/07_pandas_essentials.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/07_pandas_essentials.ipynb) |
| 8 | **Data Cleaning and Preprocessing**<br>missing values, dtypes, duplicates, outliers, scaling, encoding | [45 min](./teaching/02_advanced/08_data_cleaning_preprocessing.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/08_data_cleaning_preprocessing.ipynb) | [22 exercises](./self_study/02_advanced/08_data_cleaning_preprocessing.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/08_data_cleaning_preprocessing.ipynb) |
| 9 | **Visualisation with Matplotlib**<br>Figure and Axes, choosing a chart, subplots, misleading charts | [45 min](./teaching/02_advanced/09_visualization_matplotlib.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/09_visualization_matplotlib.ipynb) | [22 exercises](./self_study/02_advanced/09_visualization_matplotlib.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/09_visualization_matplotlib.ipynb) |
| 10 | **Visualisation with Seaborn**<br>long data, distributions, categories, facets, heatmaps | [45 min](./teaching/02_advanced/10_visualization_seaborn.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/10_visualization_seaborn.ipynb) | [23 exercises](./self_study/02_advanced/10_visualization_seaborn.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/10_visualization_seaborn.ipynb) |
| 11 | **Exploratory Data Analysis**<br>an EDA workflow on real data, correlation and its limits | [45 min](./teaching/02_advanced/11_exploratory_data_analysis.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/11_exploratory_data_analysis.ipynb) | [22 exercises](./self_study/02_advanced/11_exploratory_data_analysis.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/11_exploratory_data_analysis.ipynb) |
| 12 | **Machine Learning Basics**<br>features and target, train/test, evaluation, overfitting | [45 min](./teaching/02_advanced/12_machine_learning_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/12_machine_learning_basics.ipynb) | [22 exercises](./self_study/02_advanced/12_machine_learning_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/12_machine_learning_basics.ipynb) |
| 13 | **The Scikit-Learn Workflow**<br>pipelines, leakage, cross-validation, tuning | [45 min](./teaching/02_advanced/13_scikit_learn_workflow.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/13_scikit_learn_workflow.ipynb) | [23 exercises](./self_study/02_advanced/13_scikit_learn_workflow.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/13_scikit_learn_workflow.ipynb) |
| 14 | **PyTorch Basics**<br>tensors, autograd, a small neural network, the training loop | [45 min](./teaching/02_advanced/14_pytorch_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/14_pytorch_basics.ipynb) | [22 exercises](./self_study/02_advanced/14_pytorch_basics.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/14_pytorch_basics.ipynb) |
| 15 | **Capstone Project**<br>a venue decision from weather data, from brief to recommendation | [60 min](./teaching/02_advanced/15_capstone_project.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/15_capstone_project.ipynb) | [21 exercises](./self_study/02_advanced/15_capstone_project.ipynb)<br>[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/02_advanced/15_capstone_project.ipynb) |

## 🔁 Mixed reviews

Exercises across several notebooks, without a hint which topic is needed. They exist only
in the self-study version.

| Notebook | When | Covers | Time | Exercises | |
|---|---|---|---|:--:|---|
| [Review 1 · The introduction](./self_study/03_review/01_introduction.ipynb) | after the introduction | introduction 1 to 5 | 2 h | 15 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/01_introduction.ipynb) |
| [Review 2 · Python core](./self_study/03_review/02_python_core.ipynb) | after advanced notebook 5 | advanced 1 to 5 | 2.5 h | 14 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/02_python_core.ipynb) |
| [Review 3 · Data and charts](./self_study/03_review/03_data_and_charts.ipynb) | after advanced notebook 11 | advanced 6 to 11 | 3 h | 15 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/03_data_and_charts.ipynb) |
| [Review 4 · Machine learning](./self_study/03_review/04_machine_learning.ipynb) | after advanced notebook 15 | advanced 12 to 15 | 3 h | 13 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/self_study/03_review/04_machine_learning.ipynb) |

## ☁️ Working in Google Colab

Click a badge above, or the badge in the first cell of a notebook. No installation and no
local files are needed. (Only self-study notebook 13 downloads one public data set.)

1. Colab opens the notebook read-only from GitHub. Choose **File → Save a copy in Drive**
   once, so that your changes are kept.
2. Choose **Runtime → Run all**.
3. The links between the notebooks open the next one in Colab, also from a saved copy.

## 🛠️ Changing the notebooks

Edit the notebooks directly, in Jupyter, VS Code or Colab. Two small tools help:

```bash
make python-course                                        # run every notebook and every solution
python3 Python_Course/tools/check_course.py --write FILE  # refresh all outputs of a notebook
python3 Python_Course/tools/embed_figures.py              # redraw the diagrams after a change
```

- **The check** runs all notebooks from top to bottom, and also every solution, at the place
  where a student would try it. It reports errors, solutions that print something else than
  they state, solutions that would break a later cell, and links to notebooks that do not exist.
- **With `--write`** it stores fresh outputs in the notebooks you name: below the code cells,
  and below the solutions. Use it after you have changed code or a solution.
- **The charts** share one look. The cell *Chart style* at the top of a notebook defines the
  colours, fonts and sizes. The colours were chosen so that people with colour blindness can
  tell them apart.
- **The diagrams** are drawn by the scripts in [`tools/figures/`](./tools/figures/), one file
  per notebook. They are stored inside the notebooks, because Colab opens a notebook without
  the files around it. Their font, IBM Plex, is in [`tools/fonts/`](./tools/fonts/) (SIL Open
  Font License).

## Source

The course is based on
[BridgingAISocietySummerSchools/Python-for-Data-Science-Workshop](https://github.com/BridgingAISocietySummerSchools/Python-for-Data-Science-Workshop)
at commit `94930a6`, part of the
[Bridging AI & Society Summer Schools](https://bridgingaiandsociety.org).
It is licensed under the MIT License (see [`LICENSE`](./LICENSE)), copyright the Python Data
Science Course authors.

The self-study notebooks extend the original ones. The teaching notebooks, the diagrams, the
quizzes, the practice sets and the reviews were added in this repository.
