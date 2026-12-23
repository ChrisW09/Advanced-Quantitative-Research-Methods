"""Diagrams for advanced notebook 12, Machine Learning Basics."""

import matplotlib.pyplot as plt
import numpy as np

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, figure, label)


@figure("adv_12_rules")
def rules():
    fig, ax = canvas(10, 3.9)
    for y, title, color, first, second, verb, result in (
            (2.15, "Programming", GREY, "data", "rules", "run", "answers"),
            (0.2, "Machine learning", BLUE, "data", "answers", "learn", "rules")):
        label(ax, 0.2, y + 0.75, title, size=17, bold=True, color=color, ha="left")
        for x, text in ((2.7, first), (4.5, second)):
            special = text == "rules"
            box(ax, x, y + 0.35, 1.5, 0.8, text, color=AMBER if special else GREY, size=17,
                bold=special)
        label(ax, 4.35, y + 0.75, "+", size=20, bold=True)
        arrow(ax, (6.15, y + 0.75), (7.6, y + 0.75), color=color, lw=3, head=20)
        label(ax, 6.85, y + 1.05, verb, size=15, color=color, bold=True)
        special = result == "rules"
        box(ax, 7.8, y + 0.25, 1.9, 1.0, result, color=AMBER if special else GREY, size=19,
            bold=True)
    label(ax, 8.75, 0.2, "= the model", size=15, color=AMBER, bold=True)
    return fig


@figure("adv_12_map")
def task_map():
    fig, ax = canvas(10, 5.4)
    box(ax, 2.6, 4.6, 4.8, 0.7, "Do you know the right answers?", color=INK, size=17, bold=True)
    arrow(ax, (4.0, 4.55), (3.4, 3.95))
    arrow(ax, (6.4, 4.55), (8.3, 3.95))
    label(ax, 3.35, 4.3, "yes", size=16, bold=True)
    label(ax, 7.9, 4.38, "no", size=16, bold=True)
    box(ax, 1.7, 3.25, 3.4, 0.65, "Supervised", color=BLUE, size=17, bold=True)
    box(ax, 7.2, 3.25, 2.5, 0.65, "Unsupervised", color=PURPLE, size=17, bold=True)
    arrow(ax, (2.6, 3.2), (1.75, 2.85), color=BLUE)
    arrow(ax, (4.2, 3.2), (5.0, 2.85), color=BLUE)
    arrow(ax, (8.45, 3.2), (8.45, 2.85), color=PURPLE)

    rng = np.random.default_rng(5)
    lefts = (0.3, 3.65, 7.0)
    for x in lefts:
        ax.add_patch(plt.Rectangle((x, 1.0), 2.8, 1.75, facecolor="#f8f9fb", edgecolor="#d6dae0",
                                   lw=1.2, zorder=1))
    # classification: two known groups and a line between them
    for cx, cy, color, marker in ((1.05, 2.15, BLUE, "o"), (2.35, 1.55, AMBER, "^")):
        ax.scatter(cx + rng.normal(0, 0.22, 12), cy + rng.normal(0, 0.17, 12), color=color,
                   marker=marker, s=38, zorder=3)
    ax.plot([1.0, 2.45], [1.15, 2.6], color=INK, lw=2.4, zorder=4)
    # regression: a number that rises, and the fitted line
    x = np.linspace(3.95, 6.15, 17)
    ax.scatter(x, 1.3 + 0.48 * (x - 3.95) + rng.normal(0, 0.13, 17), color=BLUE, s=38, zorder=3)
    ax.plot([3.9, 6.2], [1.28, 2.38], color=INK, lw=2.4, zorder=4)
    # clustering: grey points without labels, circled
    for cx, cy in ((7.65, 2.2), (9.05, 2.1), (8.35, 1.4)):
        ax.scatter(cx + rng.uniform(-0.25, 0.25, 9), cy + rng.uniform(-0.18, 0.18, 9), color=GREY,
                   s=38, zorder=3)
        ax.add_patch(plt.matplotlib.patches.Ellipse((cx, cy), 0.95, 0.62, facecolor="none",
                                                    edgecolor=PURPLE, lw=2, ls="--", zorder=4))
    for x, name, example, color in ((1.7, "Classification", "which category?", BLUE),
                                    (5.05, "Regression", "how much?", BLUE),
                                    (8.4, "Clustering", "which groups?", PURPLE)):
        label(ax, x, 0.68, name, size=17, bold=True, color=color)
        label(ax, x, 0.28, example, size=15, color=GREY)
    return fig


@figure("adv_12_xy")
def x_and_y():
    fig, ax = canvas(10, 3.9)
    header = ("mean radius", "mean texture", "mean area", "...", "diagnosis")
    rows = (("17.99", "10.38", "1001", "...", "malignant"), ("20.57", "17.77", "1326", "...", "malignant"),
            ("13.54", "14.36", "566", "...", "benign"), ("13.08", "15.71", "520", "...", "benign"))
    widths = (1.55, 1.55, 1.55, 0.7, 1.7)
    lefts = [0.35 + sum(widths[:j]) + (0.3 if j == 4 else 0) for j in range(5)]
    for i, row in enumerate((header,) + rows):
        y = 2.55 - 0.47 * i
        for j, value in enumerate(row):
            color = AMBER if j == 4 else BLUE
            ax.add_patch(plt.Rectangle((lefts[j], y), widths[j], 0.47, zorder=2, lw=1.2,
                                       facecolor=color if i == 0 else TINT[color],
                                       edgecolor=WHITE))
            label(ax, lefts[j] + widths[j] / 2, y + 0.235, value, size=14, bold=i == 0,
                  color=WHITE if i == 0 else INK)
    label(ax, 3.02, 3.5, "X", size=24, bold=True, color=BLUE)
    label(ax, 3.3, 3.5, "features: what you know", size=16, color=BLUE, ha="left")
    label(ax, 6.55, 3.5, "y", size=24, bold=True, color=AMBER)
    label(ax, 6.8, 3.5, "target: what you want", size=16, color=AMBER, ha="left")
    arrow(ax, (8.35, 1.38), (7.85, 1.38), color=INK)
    label(ax, 8.45, 1.38, "one row =\none biopsy", size=15, ha="left")
    label(ax, 3.0, 0.32, "30 columns", size=15, color=BLUE)
    label(ax, 6.85, 0.32, "1 column", size=15, color=AMBER)
    return fig


@figure("adv_12_split")
def split():
    fig, ax = canvas(10, 3.7)
    box(ax, 0.3, 2.65, 9.4, 0.75, "all data", color=GREY, size=17, bold=True)
    arrow(ax, (3.75, 2.6), (3.75, 2.05), color=BLUE)
    arrow(ax, (8.55, 2.6), (8.55, 2.05), color=AMBER)
    box(ax, 0.3, 1.15, 6.95, 0.85, "75 %  training data", color=BLUE, size=18, bold=True)
    box(ax, 7.4, 1.15, 2.3, 0.85, "25 %  test data", color=AMBER, size=17, bold=True)
    label(ax, 3.75, 0.75, "practice questions, with answers", size=16)
    label(ax, 3.75, 0.35, "the model learns here", size=15, color=GREY)
    label(ax, 8.55, 0.75, "the exam", size=16)
    label(ax, 8.55, 0.35, "new questions", size=15, color=GREY)
    return fig


@figure("adv_12_tree")
def tree():
    # The first two questions that DecisionTreeClassifier learns from the 426 training biopsies.
    fig, ax = canvas(10, 4.7)
    box(ax, 3.3, 3.75, 3.6, 0.75, "worst radius > 16.8 ?", color=INK, size=17, bold=True)
    arrow(ax, (4.2, 3.7), (3.1, 2.95))
    arrow(ax, (6.0, 3.7), (7.7, 2.95))
    label(ax, 3.3, 3.45, "no", size=16, bold=True)
    label(ax, 7.2, 3.45, "yes", size=16, bold=True)
    box(ax, 0.9, 2.15, 4.3, 0.75, "worst concave points > 0.136 ?", color=INK, size=17, bold=True)
    arrow(ax, (2.1, 2.1), (1.5, 1.4))
    arrow(ax, (4.0, 2.1), (4.6, 1.4))
    label(ax, 1.45, 1.82, "no", size=16, bold=True)
    label(ax, 4.75, 1.82, "yes", size=16, bold=True)
    for x, y, name, count, color in ((0.3, 0.55, "benign", "248 of 252 cases", GREEN),
                                     (3.4, 0.55, "malignant", "21 of 32 cases", RED),
                                     (6.6, 2.1, "malignant", "134 of 142 cases", RED)):
        box(ax, x, y, 2.4, 0.8, color=color)
        label(ax, x + 1.2, y + 0.53, name, size=17, bold=True, color=color)
        label(ax, x + 1.2, y + 0.22, count, size=13)
    label(ax, 7.8, 0.98, "max_depth", size=16, color=BLUE, bold=True, mono=True)
    label(ax, 7.8, 0.62, "how many questions in a row?", size=15, color=BLUE)
    label(ax, 7.8, 0.28, "here: 2", size=15, color=BLUE)
    return fig


@figure("adv_12_loop")
def loop():
    fig, ax = canvas(10, 3.3)
    steps = (("Question", "", INK), ("Data", "X, y", BLUE), ("Split", "train_test_split", AMBER),
             ("Fit", ".fit()", BLUE), ("Predict", ".predict()", BLUE), ("Evaluate", "score", GREEN))
    w = 1.42
    xs = [0.15 + i * 1.655 for i in range(6)]
    for x, (name, _, color) in zip(xs, steps):
        box(ax, x, 1.75, w, 0.8, name, color=color, size=16, bold=True)
    for a, b in zip(xs, xs[1:]):
        arrow(ax, (a + w + 0.01, 2.15), (b - 0.01, 2.15), head=12)
    for x, (_, code, color) in zip(xs, steps):
        if code:
            mono = code.startswith(".") or "_" in code
            label(ax, x + w / 2, 2.85, code, size=12 if "_" in code else 14, mono=mono, color=GREY)
    # back from Evaluate to Data and to Fit, never to Split
    ax.plot([xs[5] + w / 2, xs[5] + w / 2, xs[1] + w / 2], [1.7, 0.75, 0.75], color=GREEN, lw=2.4)
    arrow(ax, (xs[1] + w / 2, 0.75), (xs[1] + w / 2, 1.7), color=GREEN)
    arrow(ax, (xs[3] + w / 2, 0.75), (xs[3] + w / 2, 1.7), color=GREEN)
    label(ax, xs[3] + w / 2, 0.38, "improve: better columns or another model", size=16,
          color=GREEN, bold=True)
    return fig


@figure("adv_12_confusion")
def confusion():
    fig, ax = canvas(10, 4.7)
    label(ax, 3.45, 4.35, "model says\nmalignant", size=15, bold=True)
    label(ax, 6.0, 4.35, "model says\nbenign", size=15, bold=True)
    label(ax, 1.15, 3.2, "really\nmalignant", size=15, bold=True)
    label(ax, 1.15, 1.6, "really\nbenign", size=15, bold=True)
    for x, y, title, text, color in (
            (2.25, 2.5, "found", "treatment starts", GREEN), (4.8, 2.5, "missed", "nobody treats it", RED),
            (2.25, 0.9, "false alarm", "one more test", AMBER), (4.8, 0.9, "cleared", "all is well", GREEN)):
        box(ax, x, y, 2.4, 1.45, color=color)
        label(ax, x + 1.2, y + 0.92, title, size=19, bold=True, color=color)
        label(ax, x + 1.2, y + 0.45, text, size=14)
    arrow(ax, (7.35, 3.22), (7.85, 3.22), color=BLUE)
    label(ax, 7.95, 3.42, "recall", size=17, bold=True, color=BLUE, ha="left")
    label(ax, 7.95, 2.92, "share of malignant\ntumours we find", size=13, ha="left")
    arrow(ax, (3.45, 0.85), (3.45, 0.5), color=PURPLE)
    label(ax, 2.6, 0.25, "precision", size=17, bold=True, color=PURPLE)
    label(ax, 3.3, 0.25, "share of alarms that are right", size=13, ha="left")
    return fig


@figure("adv_12_fit")
def three_fits():
    fig, axes = plt.subplots(1, 3, figsize=(10, 4.2), sharey=True)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.81, bottom=0.2, wspace=0.08)

    def truth(x):
        return np.sin(2 * np.pi * x)

    rng = np.random.default_rng(339)
    x_train = np.linspace(0.02, 0.98, 10) + rng.uniform(-0.03, 0.03, 10)
    y_train = truth(x_train) + rng.normal(0, 0.28, 10)
    x_new = np.linspace(0.07, 0.93, 10)
    y_new = truth(x_new) + rng.normal(0, 0.28, 10)
    grid = np.linspace(x_train.min(), x_train.max(), 400)
    for ax, degree, title, text, color in ((axes[0], 1, "Too simple", "underfitting:\nbad on both", GREY),
                                           (axes[1], 3, "Good fit", "follows the pattern:\ngood on both", GREEN),
                                           (axes[2], 9, "Too flexible", "overfitting:\nbad on new data", RED)):
        curve = np.polynomial.Polynomial.fit(x_train, y_train, degree)
        ax.plot(grid, curve(grid), color=color, lw=3, zorder=2)
        ax.scatter(x_train, y_train, s=60, color=BLUE, zorder=3, label="training data")
        ax.scatter(x_new, y_new, s=60, facecolor=WHITE, edgecolor=AMBER, lw=2.2, zorder=3,
                   label="new data")
        ax.set_title(title, color=color, fontsize=18)
        ax.set_xlabel(text, fontsize=16)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_ylim(-2.4, 2.4)
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="upper center", ncol=2, fontsize=15, bbox_to_anchor=(0.5, 1.02))
    return fig
