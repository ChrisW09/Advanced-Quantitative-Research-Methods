# 🎓 Teaching version

Notebooks to project and explain in class. They are deliberately short: a picture or
a chart carries each idea, the code cells have only a few lines, and a small exercise
comes at least every 15 minutes. Everything that is left out here is explained in the
[self-study version](../self_study/), notebook by notebook under the same name.

## How a notebook is built

1. **Today**: three to six points, as a start.
2. **Numbered sections**: a diagram, a short code cell, one remark.
3. **✏️ Exercises** of 2 to 5 minutes, with an empty cell for the students. The
   solution is collapsed directly below, including its output.
4. **💬 Discuss**: a question for the neighbour or the whole class.
5. **🏁 Recap**: one table that can stay on the screen during questions.

## Before class

- **Run all cells once.** The outputs are stored in the notebook, so it also works
  without running anything. But the kernel needs the variables as soon as you change a value.
- **Ask the students to open the same notebook** through its Colab badge and to choose
  **File → Save a copy in Drive**. They solve the exercises in their own copy.
- **Change values live.** The 👉 marks show where it is worth it.
- **Zoom in.** In a large room, 125 to 150 % in the browser is a good size.

## Introduction: one session of 90 minutes

| Time | Notebook |
|---|---|
| 0:00 – 0:03 | Welcome; everybody opens notebook 1 |
| 0:03 – 0:19 | [1 · Welcome to Python](01_introduction/01_welcome_to_python.ipynb) |
| 0:19 – 0:36 | [2 · Data Structures](01_introduction/02_data_structures.ipynb) |
| 0:36 – 0:51 | [3 · Control Flow](01_introduction/03_control_flow.ipynb) |
| 0:51 – 1:07 | [4 · Functions](01_introduction/04_functions.ipynb) |
| 1:07 – 1:28 | [5 · First Steps with Pandas](01_introduction/05_pandas_intro.ipynb) |
| 1:28 – 1:30 | How to continue: the self-study version |
| *spare time* | [Bonus · A First Look at Seaborn](01_introduction/06_seaborn_intro.ipynb), about 10 min |

The plan has no buffer, and the times are estimates. `range()` and `while` at the end of
notebook 3 are extra (3 min) and not part of the plan. If the group is slower, leave out the
discussions first, then the second exercises of notebooks 3 and 4. Keep the full time for
notebook 5: this is where everything comes together.

## Advanced track: fifteen sessions

Together about 11.5 hours. Each notebook fits into one teaching unit of 45 minutes, or into 90 minutes
if the students also start with the practice set of the self-study version.

| # | Notebook | Time | Exercises | |
|:--:|---|---|:--:|---|
| 1 | **[Python Basics](02_advanced/01_python_basics.ipynb)**<br>types, conversion pitfalls, rounding, float precision, strings | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/01_python_basics.ipynb) |
| 2 | **[Control Structures](02_advanced/02_control_structures.ipynb)**<br>loops in depth, convergence, `break`/`continue`, `try`/`except` | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/02_control_structures.ipynb) |
| 3 | **[Lists and Sequences](02_advanced/03_lists_data_structures.ipynb)**<br>slicing, list methods, aliasing, `zip`, comprehensions | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/03_lists_data_structures.ipynb) |
| 4 | **[Dictionaries and Nested Data](02_advanced/04_dictionaries_advanced.ipynb)**<br>nested structures, counting, grouping, JSON | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/04_dictionaries_advanced.ipynb) |
| 5 | **[Functions and Modules](02_advanced/05_functions_and_modules.ipynb)**<br>`return`, defaults and named arguments, scope, lambdas, imports | 45 min | 4 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/05_functions_and_modules.ipynb) |
| 6 | **[NumPy Fundamentals](02_advanced/06_numpy_fundamentals.ipynb)**<br>arrays, vectorisation, masks, broadcasting, axes | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/06_numpy_fundamentals.ipynb) |
| 7 | **[Pandas Essentials](02_advanced/07_pandas_essentials.ipynb)**<br>`loc`/`iloc`, boolean masks, new columns, `groupby` | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/07_pandas_essentials.ipynb) |
| 8 | **[Data Cleaning and Preprocessing](02_advanced/08_data_cleaning_preprocessing.ipynb)**<br>missing values, dtypes, duplicates, outliers, scaling, encoding | 45 min | 4 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/08_data_cleaning_preprocessing.ipynb) |
| 9 | **[Visualisation with Matplotlib](02_advanced/09_visualization_matplotlib.ipynb)**<br>Figure and Axes, choosing a chart, subplots, misleading charts | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/09_visualization_matplotlib.ipynb) |
| 10 | **[Visualisation with Seaborn](02_advanced/10_visualization_seaborn.ipynb)**<br>long data, distributions, categories, facets, heatmaps | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/10_visualization_seaborn.ipynb) |
| 11 | **[Exploratory Data Analysis](02_advanced/11_exploratory_data_analysis.ipynb)**<br>an EDA workflow on real data, correlation and its limits | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/11_exploratory_data_analysis.ipynb) |
| 12 | **[Machine Learning Basics](02_advanced/12_machine_learning_basics.ipynb)**<br>features and target, train/test, evaluation, overfitting | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/12_machine_learning_basics.ipynb) |
| 13 | **[The Scikit-Learn Workflow](02_advanced/13_scikit_learn_workflow.ipynb)**<br>pipelines, leakage, cross-validation, tuning | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/13_scikit_learn_workflow.ipynb) |
| 14 | **[PyTorch Basics](02_advanced/14_pytorch_basics.ipynb)**<br>tensors, autograd, a small neural network, the training loop | 45 min | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/14_pytorch_basics.ipynb) |
| 15 | **[Capstone Project](02_advanced/15_capstone_project.ipynb)**<br>a venue decision from weather data, from brief to recommendation | 60 min | 4 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Advanced-Quantitative-Research-Methods/blob/main/Python_Course/teaching/02_advanced/15_capstone_project.ipynb) |

After notebooks 5, 11 and 15, a [mixed review](../self_study/README.md#-mixed-reviews) from the
self-study version fits as homework, or as a session for questions.
