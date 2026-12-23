"""Diagrams for advanced notebook 2, Control Structures."""

from matplotlib.patches import Polygon

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow,
                     box, canvas, cells, figure, label)


def question(ax, x, y, w, h, text, color=BLUE, size=15, mono=True):
    """A diamond with its centre at (x, y), for a yes / no question."""
    ax.add_patch(Polygon([(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)],
                         facecolor=TINT[color], edgecolor=color, lw=2, zorder=2))
    label(ax, x, y, text, size=size, mono=mono, bold=True)


@figure("adv_02_branches")
def branches():
    fig, ax = canvas(10, 3.7)
    label(ax, 0.75, 2.6, "score = 82", mono=True, size=15, bold=True)
    steps = ((2.65, "score >= 90", "A"), (5.15, "score >= 80", "B"), (7.65, "score >= 70", "C"))
    arrow(ax, (0.2, 2.2), (1.6, 2.2), color=AMBER, lw=3)
    for i, (x, text, grade) in enumerate(steps):
        taken, seen = i == 1, i < 2
        color = BLUE if seen else GREY
        question(ax, x, 2.2, 2.06, 1.5, text, color=color, size=13)
        if i < 2:
            arrow(ax, (x + 1.05, 2.2), (x + 1.45, 2.2), color=GREY if i else AMBER, lw=2 if i else 3)
        label(ax, x + 0.28, 1.2, "yes", size=15, color=AMBER if taken else GREY, bold=taken)
        arrow(ax, (x, 1.43), (x, 0.97), color=AMBER if taken else GREY, lw=3 if taken else 2)
        box(ax, x - 0.5, 0.25, 1.0, 0.7, grade, color=AMBER if taken else GREY, mono=True,
            size=20, bold=taken)
    arrow(ax, (8.7, 2.2), (9.4, 2.2), color=GREY)
    arrow(ax, (9.4, 2.2), (9.4, 0.97), color=GREY)
    box(ax, 8.95, 0.25, 0.9, 0.7, "F", color=GREY, mono=True, size=20)
    for x in (3.9, 6.4, 9.05):
        label(ax, x, 2.52, "no", size=15, color=AMBER if x < 4 else GREY, bold=x < 4)
    label(ax, 8.0, 3.35, "not checked any more", size=15, color=GREY)
    label(ax, 5.15, 3.35, "the first true branch wins", size=15, color=AMBER, bold=True)
    return fig


@figure("adv_02_between")
def between():
    fig, ax = canvas(10, 3.4)
    left, scale = 0.6, 0.098

    def x(age):
        return left + age * scale

    for y, a, b, color, text in ((2.55, 18, 90, BLUE, "18 <= age"), (1.75, 0, 65, AMBER, "age <= 65")):
        ax.plot([x(a), x(b)], [y, y], color=color, lw=16, solid_capstyle="butt", zorder=2)
        label(ax, x((a + b) / 2), y + 0.36, text, mono=True, bold=True, color=color, size=16)
    ax.add_patch(Polygon([(x(18), 0.62), (x(65), 0.62), (x(65), 3.2), (x(18), 3.2)],
                         facecolor=TINT[GREEN], edgecolor="none", zorder=0))
    ax.plot([x(18), x(65)], [0.95, 0.95], color=GREEN, lw=16, solid_capstyle="butt", zorder=2)
    label(ax, x(41.5), 1.3, "18 <= age <= 65", mono=True, bold=True, color=GREEN, size=17)
    ax.plot([x(0), x(90)], [0.6, 0.6], color=GREY, lw=2)
    for age in (0, 18, 65, 90):
        ax.plot([x(age)] * 2, [0.52, 0.68], color=GREY, lw=2)
        label(ax, x(age), 0.28, age, mono=True, size=15)
    label(ax, x(8.5), 0.95, "below 18", size=14, color=GREY)
    label(ax, x(78), 0.95, "above 65", size=14, color=GREY)
    return fig


@figure("adv_02_truthy")
def truthy():
    fig, ax = canvas(10, 3.1)
    groups = ((0.3, RED, "counts as False", ("0", "0.0", '""', "[]", "None")),
              (5.2, GREEN, "counts as True", ("1", "-30", '"no"', "[0]", '"0"')))
    for x0, color, title, values in groups:
        box(ax, x0, 0.65, 4.5, 2.25, color=color, fill=WHITE)
        label(ax, x0 + 2.25, 2.55, title, bold=True, color=color, size=17)
        for i, value in enumerate(values):
            row, col = divmod(i, 3)
            shift = 0 if row == 0 else 0.7
            box(ax, x0 + 0.18 + col * 1.4 + shift, 1.6 - row * 0.78, 1.32, 0.64, value,
                color=color, mono=True, size=18)
    label(ax, 2.55, 0.28, "zero, empty, or no value", size=15, color=GREY)
    label(ax, 7.45, 0.28, "everything else", size=15, color=GREY)
    return fig


@figure("adv_02_loops")
def loops():
    fig, ax = canvas(10, 4.6)
    for x, color, title, ask, body, note in (
            (2.6, BLUE, "for", "an item left?", "run the block\nwith this item",
             "the number of rounds is known"),
            (7.6, AMBER, "while", "condition true?", "run the block and\nchange something",
             "the number of rounds is not known")):
        label(ax, x - 0.4, 4.3, title, mono=True, bold=True, size=22, color=color)
        question(ax, x - 0.4, 3.05, 2.9, 1.5, ask, color=color, size=15, mono=False)
        box(ax, x - 1.55, 0.75, 2.3, 0.95, body, color=color, size=15)
        arrow(ax, (x - 0.4, 2.28), (x - 0.4, 1.73), color=INK)
        label(ax, x - 0.02, 2.02, "yes", size=15)
        ax.plot([x - 1.57, x - 2.1, x - 2.1], [1.22, 1.22, 3.05], color=INK, lw=2.2)
        arrow(ax, (x - 2.1, 3.05), (x - 1.87, 3.05), color=INK)
        arrow(ax, (x + 1.07, 3.05), (x + 1.6, 3.05), color=GREY)
        label(ax, x + 1.32, 3.32, "no", size=15, color=GREY)
        label(ax, x + 1.98, 3.05, "go\non", size=15, color=GREY)
        label(ax, x - 0.2, 0.3, note, size=15, color=GREY)
    ax.plot([5.02, 5.02], [0.2, 4.4], color="#d6dae0", lw=1.5)
    return fig


@figure("adv_02_break_continue")
def break_continue():
    fig, ax = canvas(10, 4.3)
    w, x0 = 1.0, 2.55
    label(ax, 0.3, 3.45, "break", mono=True, bold=True, size=20, color=RED, ha="left")
    label(ax, 0.3, 3.05, "leave the loop", size=15, ha="left")
    values = ("24.1", "26.3", "23.8", "31.2", "28.9", "33.4", "25.0")
    for i, value in enumerate(values):
        color = BLUE if i < 3 else RED if i == 3 else GREY
        box(ax, x0 + i * w, 2.9, 0.94, 0.75, value, color=color, mono=True, size=16,
            bold=i == 3, dashed=i > 3, text_color=INK if i < 4 else GREY)
        if i < 3:
            arrow(ax, (x0 + i * w + 0.47, 3.72), (x0 + (i + 1) * w + 0.43, 3.72), curve=-0.45,
                  color=BLUE, head=13)
    label(ax, x0 + 3.47 * w, 2.6, "above 30: stop", size=15, color=RED, bold=True)
    label(ax, x0 + 5.6 * w, 2.6, "never read", size=15, color=GREY)

    label(ax, 0.3, 1.25, "continue", mono=True, bold=True, size=20, color=AMBER, ha="left")
    label(ax, 0.3, 0.85, "skip this item", size=15, ha="left")
    values = (12, -3, 8, -1, 15, -7, 22)
    good = [i for i, v in enumerate(values) if v > 0]
    for i, value in enumerate(values):
        ok = value > 0
        box(ax, x0 + i * w, 0.7, 0.94, 0.75, value, color=BLUE if ok else AMBER, mono=True, size=16,
            dashed=not ok, text_color=INK if ok else GREY)
    for a, b in zip(good, good[1:]):
        arrow(ax, (x0 + a * w + 0.5, 1.5), (x0 + b * w + 0.42, 1.5), curve=-0.3, color=BLUE, head=13)
    label(ax, x0 + 3.47 * w, 0.35, "negative: go straight to the next one", size=15, color=AMBER,
          bold=True)
    return fig


@figure("adv_02_try")
def try_paths():
    fig, ax = canvas(10, 3.9)
    box(ax, 0.3, 1.5, 3.0, 0.95, "float(raw)", color=BLUE, mono=True, size=19, bold=True)
    label(ax, 1.8, 2.75, "try", mono=True, bold=True, color=BLUE, size=19)
    rows = ((3.05, GREEN, '"21.0"', "works", "keep the value"),
            (1.6, AMBER, '"n/a"', "ValueError", "except: skip this row"),
            (0.15, RED, "a bug in your code", "other error", "the program stops: good!"))
    for y, color, raw, event, result in rows:
        arrow(ax, (3.4, 1.98), (4.15, y + 0.4), color=color, lw=2.6)
        label(ax, 5.15, y + 0.56, raw, mono=raw[0] == '"', size=16 if raw[0] == '"' else 15)
        label(ax, 5.15, y + 0.2, event, size=15, bold=True, color=color)
        box(ax, 6.6, y, 3.1, 0.75, result, color=color, size=15)
        arrow(ax, (6.15, y + 0.38), (6.55, y + 0.38), color=color)
    return fig
