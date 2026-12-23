"""Diagrams for advanced notebook 14, PyTorch basics."""

import math

import numpy as np

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, cells, figure, label)


@figure("adv_14_shapes")
def shapes():
    fig, ax = canvas(10, 3.9)
    label(ax, 0.85, 3.6, "one number", bold=True, size=15)
    cells(ax, 0.5, 2.0, ["7"], w=0.72, h=0.62, color=PURPLE)
    label(ax, 0.85, 0.55, "( )", mono=True, size=17, color=PURPLE, bold=True)

    label(ax, 3.0, 3.6, "vector", bold=True, size=15)
    cells(ax, 1.9, 2.0, ["3", "1", "4"], w=0.72, h=0.62, color=BLUE)
    label(ax, 2.97, 0.55, "(3,)", mono=True, size=17, color=BLUE, bold=True)

    label(ax, 5.65, 3.6, "table", bold=True, size=15)
    for i, row in enumerate((["5", "2", "4"], ["1", "3", "3"], ["4", "4", "2"], ["2", "5", "1"])):
        cells(ax, 4.6, 2.75 - i * 0.62, row, w=0.72, h=0.57, color=GREEN)
    label(ax, 5.67, 0.55, "(4, 3)", mono=True, size=17, color=GREEN, bold=True)
    label(ax, 5.67, 0.12, "4 rows, 3 columns", size=14, color=GREY)

    label(ax, 8.6, 3.6, "stack of tables", bold=True, size=15)
    front = (["6", "0", "9"], ["2", "8", "1"], ["7", "3", "5"], ["4", "1", "8"])
    for k in (1, 0):
        for i in range(4):
            cells(ax, 7.4 + k * 0.32, 2.6 - i * 0.55 + k * 0.28, ["", "", ""] if k else front[i],
                  w=0.68, h=0.5, color=AMBER)
    label(ax, 8.6, 0.55, "(2, 4, 3)", mono=True, size=17, color=AMBER, bold=True)
    label(ax, 8.6, 0.12, "2 tables of 4 × 3", size=14, color=GREY)
    return fig


@figure("adv_14_slope")
def slope():
    fig, ax = canvas(10, 4.4)
    # The curve lives on its own scale: weight 0..10 -> x, loss 0..25 -> y.
    def place(w):
        return 1.2 + 0.78 * w, 0.95 + 0.115 * (w - 5) ** 2

    ws = np.linspace(-0.1, 10.1, 200)
    ax.plot(*place(ws), color=BLUE, lw=4, zorder=3, solid_capstyle="round")
    arrow(ax, (0.8, 0.55), (9.5, 0.55), color=GREY, lw=1.6)
    arrow(ax, (0.8, 0.55), (0.8, 4.2), color=GREY, lw=1.6)
    label(ax, 9.35, 0.25, "weight", color=GREY, ha="right")
    label(ax, 0.95, 4.15, "loss", color=GREY, ha="left")
    for w, color in ((1.4, RED), (8.6, RED), (5, GREEN)):
        x, y = place(w)
        rise = 0.23 * (w - 5) / 0.78
        ax.plot([x - 0.75, x + 0.75], [y - 0.75 * rise, y + 0.75 * rise], color=color, lw=2.5, zorder=4)
        ax.plot(x, y, "o", color=color, ms=15, zorder=6)
    label(ax, 2.95, 3.35, "slope is negative:\nincrease the weight", color=RED, ha="left", size=16)
    label(ax, 7.35, 3.35, "slope is positive:\ndecrease the weight", color=RED, ha="right", size=16)
    label(ax, 5.1, 1.5, "slope is 0: done", color=GREEN, bold=True, size=16)
    y = place(1.4)[1]
    arrow(ax, (2.5, y), (3.7, y), color=INK, lw=3.5, head=24)
    arrow(ax, (7.7, y), (6.5, y), color=INK, lw=3.5, head=24)
    return fig


def _network(n_in, n_out, inputs, outputs, code, total):
    fig, ax = canvas(10, 4.9)
    left, middle, right = 2.1, 5.0, 7.9

    def ys(n, gap):
        return [2.45 + (n - 1) / 2 * gap - i * gap for i in range(n)]

    hidden = ys(6, 0.55)
    ins, outs = ys(n_in, 0.75), ys(n_out, 0.9)
    for y0 in ins:
        for y1 in hidden:
            ax.plot([left, middle], [y0, y1], color="#c9d0da", lw=1.3, zorder=1)
    for y0 in hidden:
        for y1 in outs:
            ax.plot([middle, right], [y0, y1], color="#c9d0da", lw=1.3, zorder=1)
    for x, group, color in ((left, ins, BLUE), (middle, hidden, AMBER), (right, outs, GREEN)):
        for y in group:
            ax.plot(x, y, "o", ms=27, mfc=TINT[color], mec=color, mew=2.5, zorder=3)
    for y, text in zip(ins, inputs):
        label(ax, left - 0.35, y, text, ha="right", size=15, color=BLUE)
    for y, text in zip(outs, outputs):
        label(ax, right + 0.35, y, text, ha="left", size=15, color=GREEN)
    label(ax, middle, 0.55, "16 hidden units (6 drawn)", size=14, color=AMBER)
    box(ax, 1.75, 4.2, 2.5, 0.55, code[0], color=INK, mono=True, size=14)
    box(ax, 4.3, 4.2, 1.4, 0.55, "nn.ReLU()", color=AMBER, mono=True, size=14, bold=True)
    box(ax, 5.75, 4.2, 2.5, 0.55, code[1], color=INK, mono=True, size=14)
    label(ax, 5, 0.12, total, size=15, color=GREY)
    return fig


@figure("adv_14_network")
def network():
    return _network(2, 2, ["feature 1", "feature 2"], ["score group 0", "score group 1"],
                    ("nn.Linear(2, 16)", "nn.Linear(16, 2)"),
                    "Every line is one weight that training can change.")


@figure("adv_14_network_iris")
def network_iris():
    return _network(4, 3, ["sepal length", "sepal width", "petal length", "petal width"],
                    ["score setosa", "score versicolor", "score virginica"],
                    ("nn.Linear(4, 16)", "nn.Linear(16, 3)"),
                    "Every line is one weight that training can change.")


@figure("adv_14_loop")
def loop():
    fig, ax = canvas(10, 5.3)
    steps = (("1  predict", "pred = net(X)", BLUE), ("2  measure the error", "loss = loss_fn(pred, y)", AMBER),
             ("3  delete old slopes", "optimizer.zero_grad()", GREY),
             ("4  compute slopes", "loss.backward()", PURPLE), ("5  improve the weights", "optimizer.step()", GREEN))
    cx, cy, rx, ry = 5.0, 2.6, 3.45, 1.95
    angles = [90, 18, -50, -130, 162]
    spots = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in angles]
    for (x, y), (title, code, color) in zip(spots, steps):
        box(ax, x - 1.5, y - 0.52, 3.0, 1.04, color=color)
        label(ax, x, y + 0.2, title, bold=True, size=16, color=INK if color == GREY else color)
        label(ax, x, y - 0.22, code, mono=True, size=13)
    arrow(ax, (6.6, 4.5), (7.9, 3.82), color=INK, curve=-0.2)
    arrow(ax, (8.4, 2.6), (7.9, 1.72), color=INK, curve=-0.15)
    arrow(ax, (5.62, 1.1), (4.38, 1.1), color=INK)
    arrow(ax, (2.1, 1.72), (1.6, 2.6), color=INK, curve=-0.15)
    arrow(ax, (2.1, 3.82), (3.4, 4.5), color=INK, curve=-0.2)
    label(ax, cx, 2.95, "repeat", bold=True, size=22)
    label(ax, cx, 2.5, "hundreds of times", size=16, color=GREY)
    return fig
