"""Diagrams for advanced notebook 6, NumPy Fundamentals."""

import matplotlib.pyplot as plt

from .common import (AMBER, BLUE, GREEN, GREY, INK, RED, WHITE, arrow, box,
                     canvas, cells, figure, label)


@figure("adv_06_loop")
def loop_or_array():
    fig, ax = canvas(10, 3.5)
    celsius, fahrenheit = (0, 10, 20, 30), (32, 50, 68, 86)
    label(ax, 2.3, 3.25, "list: one by one", bold=True)
    label(ax, 7.6, 3.25, "array: all at once", bold=True)
    for i, (c, f) in enumerate(zip(celsius, fahrenheit)):
        x = 0.3 + i * 1.05
        box(ax, x, 2.2, 0.95, 0.65, c, color=GREY, mono=True, size=17)
        arrow(ax, (x + 0.47, 2.12), (x + 0.47, 1.2), color=GREY)
        label(ax, x + 0.52, 1.66, f"step {i + 1}", size=13, color=GREY, ha="left" if i < 4 else "right")
        box(ax, x, 0.45, 0.95, 0.65, f, color=GREY, mono=True, size=17)
        box(ax, 5.6 + i * 1.0, 2.2, 0.95, 0.65, c, color=BLUE, mono=True, size=17)
        box(ax, 5.6 + i * 1.0, 0.45, 0.95, 0.65, f, color=GREEN, mono=True, size=17)
    ax.plot([5.05, 5.05], [0.3, 3.35], color="#d6dae0", lw=1.5)
    box(ax, 6.05, 1.32, 3.05, 0.62, "* 9 / 5 + 32", color=AMBER, mono=True, size=18, bold=True)
    arrow(ax, (7.57, 1.3), (7.57, 1.13), color=AMBER, lw=3)
    ax.plot([7.57, 7.57], [2.18, 1.96], color=AMBER, lw=3)
    return fig


def _grid(ax, x, y, marked, title, color, w=0.52, h=0.5):
    """The 4 x 5 matrix 1..20 with some cells marked; (x, y) is its top left corner."""
    for r in range(4):
        label(ax, x - 0.2, y - (r + 0.5) * h, r, size=13, color=GREY, mono=True)
        for c in range(5):
            hit = (r, c) in marked
            box(ax, x + c * w, y - (r + 1) * h, w * 0.95, h * 0.94, r * 5 + c + 1, size=13.5, mono=True,
                color=color if hit else "#c9ced6", fill=None if hit else WHITE, bold=hit,
                lw=2.4 if hit else 1.0, radius=0.05)
    for c in range(5):
        label(ax, x + (c + 0.48) * w, y + 0.17, c, size=13, color=GREY, mono=True)
    label(ax, x + 2.5 * w, y + 0.62, title, mono=True, bold=True, size=18, color=color)


@figure("adv_06_slice")
def slicing():
    fig, ax = canvas(10, 3.9)
    top = 2.95
    _grid(ax, 0.45, top, {(1, 2)}, "A[1, 2]", BLUE)
    _grid(ax, 3.85, top, {(r, 2) for r in range(4)}, "A[:, 2]", GREEN)
    _grid(ax, 7.25, top, {(r, c) for r in (1, 2) for c in (0, 1)}, "A[1:3, 0:2]", AMBER)
    label(ax, 1.75, 0.5, "row 1, column 2", size=15, color=BLUE, bold=True)
    label(ax, 5.15, 0.5, "all rows, column 2", size=15, color=GREEN, bold=True)
    label(ax, 8.55, 0.5, "rows 1–2, columns 0–1", size=15, color=AMBER, bold=True)
    return fig


@figure("adv_06_mask")
def masking():
    fig, ax = canvas(10, 3.5)
    x = (10, 25, 7, 18, 33, 2, 41, 9)
    hits = [i for i, v in enumerate(x) if v > 15]
    left, w = 1.75, 1.0
    label(ax, 0.2, 2.95, "x", mono=True, bold=True, size=17, ha="left")
    label(ax, 0.2, 1.78, "x > 15", mono=True, bold=True, size=17, ha="left")
    label(ax, 0.2, 0.5, "x[x > 15]", mono=True, bold=True, size=16, ha="left", color=AMBER)
    for i, v in enumerate(x):
        hit = i in hits
        box(ax, left + i * w, 2.62, 0.93, 0.66, v, color=AMBER if hit else GREY, mono=True, size=17, bold=hit)
        box(ax, left + i * w, 1.5, 0.93, 0.56, hit, color=GREEN if hit else "#c9ced6",
            fill=GREEN if hit else WHITE, text_color=WHITE if hit else GREY, mono=True, size=13.5, bold=hit)
        ax.plot([left + (i + 0.465) * w] * 2, [2.58, 2.1], color=GREEN if hit else "#c9ced6", lw=2)
    for j, i in enumerate(hits):
        box(ax, left + j * w, 0.17, 0.93, 0.66, x[i], color=AMBER, mono=True, size=17, bold=True)
        arrow(ax, (left + (i + 0.465) * w, 1.46), (left + (j + 0.465) * w, 0.88), color=AMBER, lw=1.8, head=12)
    return fig


@figure("adv_06_axes")
def axes():
    fig, ax = canvas(10, 4.3)
    x0, w, h = 2.6, 0.85, 0.62
    data = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    for r, row in enumerate(data):
        y = 3.2 - r * h
        for c, v in enumerate(row):
            box(ax, x0 + c * w, y, w * 0.95, h * 0.93, v, color=GREY, fill=WHITE, mono=True, size=17, lw=1.4)
        arrow(ax, (x0 + 4 * w + 0.05, y + h * 0.46), (x0 + 4 * w + 0.75, y + h * 0.46), color=AMBER, lw=2.6)
        box(ax, x0 + 4 * w + 0.82, y, w * 0.95, h * 0.93, sum(row), color=AMBER, mono=True, size=17, bold=True)
    for c in range(4):
        cx = x0 + (c + 0.475) * w
        arrow(ax, (cx, 1.9), (cx, 1.25), color=BLUE, lw=2.6)
        box(ax, x0 + c * w, 0.6, w * 0.95, h * 0.93, sum(row[c] for row in data), color=BLUE, mono=True, size=17, bold=True)
    label(ax, 0.1, 0.9, "A.sum(axis=0)", color=BLUE, mono=True, bold=True, size=16, ha="left")
    label(ax, x0 + 2 * w, 0.25, "one number per column", color=BLUE, size=15, bold=True)
    label(ax, 8.0, 3.5, "A.sum(axis=1)", color=AMBER, mono=True, bold=True, size=16, ha="left")
    label(ax, 8.0, 2.88, "one number", color=AMBER, size=15, bold=True, ha="left")
    label(ax, 8.0, 2.58, "per row", color=AMBER, size=15, bold=True, ha="left")
    label(ax, 0.1, 2.9, "A", mono=True, bold=True, size=18, ha="left")
    label(ax, 0.1, 2.5, "3 rows, 4 columns", size=15, color=GREY, ha="left")
    return fig


@figure("adv_06_broadcast")
def broadcasting():
    fig, ax = canvas(10, 3.5)
    w, h, top = 0.72, 0.6, 2.35
    data = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    row = (10, 20, 30, 40)
    for r in range(3):
        y = top - r * h
        for c in range(4):
            box(ax, 0.15 + c * w, y, w * 0.95, h * 0.93, data[r][c], color=GREY, fill=WHITE, mono=True, size=15, lw=1.4)
            box(ax, 3.6 + c * w, y, w * 0.95, h * 0.93, row[c], color=AMBER, fill=None if r == 0 else WHITE,
                mono=True, size=15, bold=r == 0, dashed=r > 0, lw=2 if r == 0 else 1.4,
                text_color=INK if r == 0 else GREY)
            box(ax, 7.05 + c * w, y, w * 0.95, h * 0.93, data[r][c] + row[c], color=GREEN, mono=True, size=15)
    label(ax, 3.31, 2.03, "+", size=24, bold=True)
    label(ax, 6.76, 2.03, "=", size=24, bold=True)
    for x, name, shape in ((1.58, "A", "(3, 4)"), (5.03, "row", "(4,)"), (8.48, "A + row", "(3, 4)")):
        label(ax, x, 3.25, name, mono=True, bold=True, size=17, color=AMBER if name == "row" else INK)
        label(ax, x, 0.8, "shape " + shape, size=15, color=GREY)
    label(ax, 5.03, 0.35, "NumPy repeats the row for you", color=AMBER, bold=True, size=15)
    return fig


@figure("adv_06_rule")
def broadcast_rule():
    fig, ax = canvas(10, 3.8)
    cases = (("A + row", "row", (" ", "4"), (GREEN, GREEN), "added to each row", GREEN),
             ("A + col", "col", ("3", "1"), (GREEN, AMBER), "added to each column", GREEN),
             ("A + v", "v", (" ", "3"), (GREEN, RED), "4 and 3: error", RED))
    for i, (title, name, shape, tone, text, color) in enumerate(cases):
        x = 0.9 + i * 3.35
        label(ax, x + 0.8, 3.5, title, mono=True, bold=True, size=18)
        label(ax, x - 0.2, 2.6, "A", mono=True, size=17, ha="right")
        label(ax, x - 0.2, 1.55, name, mono=True, size=17, ha="right")
        for c, (up, down) in enumerate(zip(("3", "4"), shape)):
            box(ax, x + c * 0.85, 2.25, 0.8, 0.7, up, color=tone[c], mono=True, size=18, bold=True)
            missing = down == " "
            box(ax, x + c * 0.85, 1.2, 0.8, 0.7, "1" if missing else down, color=GREY if missing else tone[c],
                fill=WHITE if missing else None, dashed=missing, mono=True, size=18, bold=not missing,
                text_color=GREY if missing else INK)
        label(ax, x + 0.82, 0.8, text, color=color, bold=True, size=15)
    label(ax, 5, 0.25, "Compare from the right: the two numbers must be equal, or one of them must be 1.",
          size=15, color=GREY)
    return fig


@figure("adv_06_view")
def view_or_copy():
    fig, ax = canvas(10, 4.3)
    x0, w, h = 3.75, 0.78, 0.66
    label(ax, 0.2, 3.62, "a slice is a view", bold=True, color=AMBER, size=17, ha="left")
    label(ax, 0.2, 3.22, "part = arr[1:4]", mono=True, size=15, ha="left")
    label(ax, 0.2, 2.86, "part[0] = 999", mono=True, size=15, ha="left")
    cells(ax, x0, 3.1, [0, 999, 2, 3, 4, 5], w=w, h=h, color=GREY, highlight=(1,), hi_color=RED, size=17)
    ax.add_patch(plt.Rectangle((x0 + w - 0.06, 3.02), 3 * w + 0.08, h + 0.16, fill=False, edgecolor=AMBER,
                               lw=3.5, zorder=6))
    label(ax, x0 + 2.5 * w, 2.72, "part: the same memory", color=AMBER, bold=True, size=14)
    label(ax, 8.6, 3.43, "arr changed", color=RED, bold=True, size=15, ha="left")
    ax.plot([0.2, 9.8], [2.3, 2.3], color="#d6dae0", lw=1.5)
    label(ax, 0.2, 1.75, "a copy is separate", bold=True, color=GREEN, size=17, ha="left")
    label(ax, 0.2, 1.35, "part = arr[1:4].copy()", mono=True, size=15, ha="left")
    label(ax, 0.2, 0.99, "part[0] = 999", mono=True, size=15, ha="left")
    cells(ax, x0, 1.4, [0, 1, 2, 3, 4, 5], w=w, h=h, color=GREY, size=17)
    cells(ax, x0 + w, 0.3, [999, 2, 3], w=w, h=h, color=GREEN, highlight=(0,), hi_color=RED, size=17)
    arrow(ax, (x0 + 2.48 * w, 1.36), (x0 + 2.48 * w, 1.0), color=GREEN, lw=2.6)
    label(ax, x0 + 4.1 * w, 0.62, "part: new memory", color=GREEN, bold=True, size=14, ha="left")
    label(ax, 8.6, 1.73, "arr is safe", color=GREEN, bold=True, size=15, ha="left")
    return fig
