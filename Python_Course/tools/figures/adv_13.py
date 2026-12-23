"""Diagrams for advanced notebook 13, the scikit-learn workflow.

One colour code in all four: blue = training rows, amber = validation rows,
purple = test rows.
"""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE, arrow, box,
                     canvas, figure, label)


@figure("adv_13_contract")
def contract():
    fig, ax = canvas(10, 4.5)
    columns = (
        (0.3, "X_train, y_train", BLUE, "fit", "a trained model"),
        (3.6, "X_test", PURPLE, "predict", "predictions"),
        (6.9, "X_test, y_test", PURPLE, "score", "one number"),
    )
    for x, data, color, method, result in columns:
        box(ax, x, 3.55, 2.8, 0.65, data, color=color, mono=True, size=15)
        arrow(ax, (x + 1.4, 3.5), (x + 1.4, 3.0), color=color)
        box(ax, x, 2.1, 2.8, 0.85, f".{method}()", color=INK, fill=INK, mono=True, size=21,
            text_color=WHITE, bold=True)
        arrow(ax, (x + 1.4, 2.05), (x + 1.4, 1.65), color=GREEN)
        box(ax, x, 0.95, 2.8, 0.65, result, color=GREEN, size=16)
    label(ax, 5, 0.42, "The same for every model, every pipeline and every grid search.",
          size=16, color=GREY)
    return fig


@figure("adv_13_leak")
def leak():
    fig, ax = canvas(10, 4.6)
    ax.plot([5, 5], [0.2, 4.4], color="#d6dae0", lw=1.5)
    for x, title, color, verdict in (
            (0.25, "Scale first, then split", RED, "The test rows are no longer unseen."),
            (5.25, "Split first, then scale", GREEN, "The test rows stay unseen.")):
        label(ax, x + 2.25, 4.25, title, color=color, bold=True, size=18)
        box(ax, x, 3.0, 3.2, 0.75, "training rows", color=BLUE, size=16)
        box(ax, x + 3.25, 3.0, 1.25, 0.75, "test rows", color=PURPLE, size=14)
        box(ax, x + 0.35, 1.25, 2.6, 0.95, "StandardScaler\nlearns the mean", color=GREY, size=15)
        arrow(ax, (x + 1.6, 2.95), (x + 1.6, 2.28), color=BLUE)
        label(ax, x + 2.25, 0.6, verdict, color=color, bold=True, size=16)
    arrow(ax, (4.1, 2.95), (3.1, 1.95), color=RED, lw=4, head=24, curve=-0.2)
    label(ax, 4.3, 2.1, "leak", color=RED, bold=True, size=18)
    label(ax, 9.1, 2.05, "used only\nat the end", color=PURPLE, size=15)
    arrow(ax, (9.1, 2.95), (9.1, 2.5), color=PURPLE)
    return fig


@figure("adv_13_pipeline")
def pipeline():
    fig, ax = canvas(10, 4.3)
    box(ax, 2.3, 0.3, 5.75, 3.8, color=GREY, fill="#f7f8fa", lw=2.5)
    label(ax, 5.17, 3.75, "Pipeline", bold=True, size=19)
    for x, name in ((2.55, '"scaler"'), (5.35, '"model"')):
        label(ax, x + 1.22, 3.25, name, mono=True, size=15, color=GREY)
    for y, method, data, color, one, two in (
            (1.95, ".fit()", "X_train", BLUE, "learn mean\nand spread", "learn the\nmodel"),
            (0.6, ".predict()", "X_test", PURPLE, "use the same\nmean, spread", "use the\nmodel")):
        box(ax, 0.2, y + 0.05, 1.5, 0.9, data, color=color, mono=True, size=16)
        arrow(ax, (1.75, y + 0.5), (2.5, y + 0.5), color=color)
        box(ax, 2.55, y, 2.4, 1.0, one, color=color, size=15)
        arrow(ax, (5.0, y + 0.5), (5.35, y + 0.5), color=color)
        box(ax, 5.4, y, 2.4, 1.0, two, color=color, size=15)
        label(ax, 0.95, y + 1.15, method, mono=True, size=14, color=color, bold=True)
    arrow(ax, (7.85, 1.1), (8.55, 1.1), color=GREEN)
    label(ax, 9.2, 1.1, "predictions", color=GREEN, bold=True, size=15)
    label(ax, 9.05, 2.45, "learns from\ntraining rows\nonly", color=BLUE, size=15)
    return fig


@figure("adv_13_kfold")
def kfold():
    fig, ax = canvas(10, 4.7)
    box(ax, 1.15, 3.95, 5.9, 0.55, "training rows, cut into 5 folds", color=BLUE, size=15)
    for i in range(5):
        y = 3.2 - i * 0.6
        label(ax, 0.6, y + 0.24, f"round {i + 1}", size=14, color=GREY)
        for j in range(5):
            held_out = i == j
            box(ax, 1.15 + j * 1.18, y, 1.13, 0.48, "check" if held_out else "learn",
                color=AMBER if held_out else BLUE, bold=held_out, size=13,
                fill=AMBER if held_out else None, text_color=WHITE if held_out else INK)
        label(ax, 7.6, y + 0.24, f"score {i + 1}", size=14, color=AMBER, bold=True)
    label(ax, 4.6, 0.3, "Five scores: their mean compares models, their spread shows the noise.",
          size=15, color=GREY)
    box(ax, 8.45, 0.8, 1.35, 3.7, color=PURPLE, dashed=True)
    label(ax, 9.12, 3.35, "test\nrows", color=PURPLE, bold=True, size=17)
    label(ax, 9.12, 1.95, "sealed\nuntil\nthe end", color=PURPLE, size=15)
    return fig
