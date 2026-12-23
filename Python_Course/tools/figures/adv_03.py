"""Diagrams for advanced notebook 3, Lists and Other Sequence Structures."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE, arrow, box,
                     canvas, cells, figure, label)


@figure("adv_03_index")
def index_boxes():
    fig, ax = canvas(10, 2.7)
    names = ['"Alice"', '"Bob"', '"Charlie"', '"Diana"']
    for i, name in enumerate(names):
        x = 1.55 + i * 2.05
        color = AMBER if i == 0 else GREEN if i == 3 else BLUE
        box(ax, x, 0.95, 1.95, 0.9, name, color=color, mono=True, size=18)
        label(ax, x + 0.97, 2.15, i, mono=True, size=18, bold=True, color=color)
        label(ax, x + 0.97, 0.62, i - 4, mono=True, size=18, bold=True, color=color)
    label(ax, 0.2, 2.15, "from the\nfront", size=14, color=GREY, ha="left")
    label(ax, 0.2, 0.62, "from the\nend", size=14, color=GREY, ha="left")
    label(ax, 2.52, 2.5, "names[0]", mono=True, size=15, color=AMBER, bold=True)
    label(ax, 8.67, 0.2, "names[-1]", mono=True, size=15, color=GREEN, bold=True)
    return fig


@figure("adv_03_slice")
def slice_cuts():
    fig, ax = canvas(10, 4.2)
    x0, w = 1.6, 1.5
    for i, value in enumerate((10, 20, 30, 40, 50)):
        color = AMBER if i < 3 else GREEN
        box(ax, x0 + i * w + 0.12, 1.65, w - 0.24, 0.9, value, color=color, mono=True, size=22)
    for k in range(6):
        x = x0 + k * w
        ax.plot([x, x], [1.35, 2.85], color=INK, lw=2.2, linestyle=(0, (3, 2)), zorder=3)
        label(ax, x, 3.08, k, mono=True, bold=True, size=18)
        if k < 5:
            label(ax, x, 1.12, k - 5, mono=True, bold=True, size=18, color=GREY)
    label(ax, 0.2, 3.08, "cuts from\nthe front", size=14, color=INK, ha="left")
    label(ax, 0.2, 1.12, "cuts from\nthe end", size=14, color=GREY, ha="left")
    ax.annotate("", (x0, 3.42), (x0 + 3 * w, 3.42), arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.4))
    label(ax, x0 + 1.5 * w, 3.8, "data[0:3]", mono=True, bold=True, color=AMBER, size=19)
    ax.annotate("", (x0 + 3 * w, 0.75), (x0 + 5 * w, 0.75), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=2.4))
    label(ax, x0 + 4 * w, 0.35, "data[-2:]", mono=True, bold=True, color=GREEN, size=19)
    return fig


@figure("adv_03_step")
def slice_steps():
    fig, ax = canvas(10, 3.5)
    x0, w = 2.35, 0.745
    values = [str(v) for v in range(10, 101, 10)]
    for r, (code, note, chosen, color) in enumerate((
            ("[::2]", "every second", range(0, 10, 2), AMBER),
            ("[1::2]", "start at 1", range(1, 10, 2), GREEN),
            ("[::-1]", "backwards", range(10), PURPLE))):
        y = 2.3 - r * 1.08
        label(ax, 0.2, y + 0.42, "data" + code, mono=True, bold=True, size=16, color=color, ha="left")
        label(ax, 0.2, y + 0.08, note, size=14, color=GREY, ha="left")
        for i, value in enumerate(values):
            on = i in chosen
            box(ax, x0 + i * w, y, w * 0.94, 0.6, value, color=color if on else GREY, mono=True,
                size=16, bold=on, dashed=not on, text_color=INK if on else GREY,
                lw=2 if on else 1.3)
            if r == 0:
                label(ax, x0 + (i + 0.47) * w, y + 0.8, i, mono=True, size=13, color=GREY)
    arrow(ax, (x0 + 10 * w - 0.1, 0.02 + 0.86), (x0 + 0.05, 0.02 + 0.86), color=PURPLE)
    return fig


@figure("adv_03_methods")
def methods():
    fig, ax = canvas(10, 4.6)
    label(ax, 1.75, 4.35, "before", size=15, color=GREY)
    label(ax, 8.0, 4.35, "after", size=15, color=GREY)
    rows = (("append(40)", (10, 20, 30, 40), (3,), GREEN), ("insert(0, 5)", (5, 10, 20, 30), (0,), GREEN),
            ("pop()", (10, 20), (), RED), ("remove(20)", (10, 30), (), RED))
    for r, (call, after, new, color) in enumerate(rows):
        y = 3.35 - r * 1.05
        gone = {2: (2,), 3: (1,)}.get(r, ())
        for i, value in enumerate((10, 20, 30)):
            out = i in gone
            box(ax, 0.55 + i * 0.82, y, 0.78, 0.72, value, color=RED if out else BLUE, mono=True,
                size=18, bold=out, dashed=out)
        arrow(ax, (3.2, y + 0.24), (5.95, y + 0.24), color=color)
        label(ax, 4.55, y + 0.54, "." + call, mono=True, bold=True, size=17, color=color)
        for i, value in enumerate(after):
            box(ax, 6.25 + i * 0.82, y, 0.78, 0.72, value, color=GREEN if i in new else BLUE,
                mono=True, size=18, bold=i in new)
    return fig


@figure("adv_03_alias")
def alias():
    fig, ax = canvas(10, 3.7)

    def tag(x, y, name, color):
        box(ax, x, y, 0.75, 0.6, name, color=color, fill=color, text_color=WHITE, mono=True,
            bold=True, size=19)

    def row(x, y, values, color):
        for i, value in enumerate(values):
            box(ax, x + i * 0.72, y, 0.68, 0.66, value, color=RED if value == 99 else color,
                mono=True, size=17, bold=value == 99)

    for x in (2.4, 7.5):
        label(ax, x, 3.02, "b.append(99)", mono=True, size=15, color=GREY)
    label(ax, 2.4, 3.4, "b = a", mono=True, bold=True, size=20)
    tag(0.25, 2.2, "a", BLUE)
    tag(0.25, 0.95, "b", AMBER)
    row(1.95, 1.55, (1, 2, 3, 99), BLUE)
    arrow(ax, (1.05, 2.48), (1.88, 2.05), color=BLUE)
    arrow(ax, (1.05, 1.27), (1.88, 1.7), color=AMBER)
    label(ax, 2.6, 0.35, "one list with two names", size=16, bold=True, color=RED)

    ax.plot([5.08, 5.08], [0.2, 3.5], color="#d6dae0", lw=1.5)
    label(ax, 7.5, 3.4, "b = a.copy()", mono=True, bold=True, size=20)
    tag(5.35, 2.2, "a", BLUE)
    tag(5.35, 0.95, "b", AMBER)
    row(6.95, 2.17, (1, 2, 3), BLUE)
    row(6.95, 0.92, (1, 2, 3, 99), AMBER)
    arrow(ax, (6.15, 2.5), (6.88, 2.5), color=BLUE)
    arrow(ax, (6.15, 1.25), (6.88, 1.25), color=AMBER)
    label(ax, 7.6, 0.35, "two lists", size=16, bold=True, color=GREEN)
    return fig


@figure("adv_03_zip")
def zip_pairs():
    fig, ax = canvas(10, 3.6)
    months, rain = ("Jan", "Feb", "Mar", "Apr"), (48, 38, 41, 33)
    label(ax, 0.2, 3.15, "months", mono=True, bold=True, color=BLUE, size=17, ha="left")
    label(ax, 0.2, 2.25, "rainfall", mono=True, bold=True, color=AMBER, size=17, ha="left")
    label(ax, 0.2, 0.55, "zip(...)", mono=True, bold=True, color=GREEN, size=17, ha="left")
    for i, (m, mm) in enumerate(zip(months, rain)):
        x = 1.75 + i * 2.05
        box(ax, x + 0.25, 2.8, 1.4, 0.7, f'"{m}"', color=BLUE, mono=True, size=18)
        box(ax, x + 0.25, 1.9, 1.4, 0.7, mm, color=AMBER, mono=True, size=18)
        arrow(ax, (x + 0.95, 1.82), (x + 0.95, 1.02), color=GREEN)
        box(ax, x, 0.2, 1.9, 0.75, f'("{m}", {mm})', color=GREEN, mono=True, size=17)
    return fig


@figure("adv_03_comprehension")
def comprehension():
    fig, ax = canvas(10, 5.0)
    parts = (("[", INK, 0.35), ("2 * x", GREEN, 1.75), ("for x in data", BLUE, 3.35),
             ("if x > 0", AMBER, 2.25), ("]", INK, 0.35))
    x = (10 - sum(p[2] for p in parts)) / 2
    for text, color, w in parts:
        if color == INK:
            label(ax, x + w / 2, 4.3, text, mono=True, size=28, bold=True)
        else:
            box(ax, x + 0.05, 3.95, w - 0.1, 0.72, text, color=color, mono=True, size=21, bold=True)
        x += w
    notes = (("3. what goes in", GREEN, 2.2), ("1. take each item", BLUE, 4.75), ("2. keep it?", AMBER, 7.55))
    for text, color, nx in notes:
        label(ax, nx, 3.65, text, size=15, color=color, bold=True)
    data = (12, -3, 8, -1, 15)
    x0, w = 3.3, 1.1
    for y, name, color in ((2.35, "data", BLUE), (1.25, "if x > 0", AMBER), (0.15, "2 * x", GREEN)):
        label(ax, 1.2, y + 0.33, name, mono=True, bold=True, color=color, size=17, ha="left")
        for i, v in enumerate(data):
            cx = x0 + i * w
            if y == 2.35:
                box(ax, cx, y, 1.0, 0.68, v, color=BLUE, mono=True, size=18)
            elif v > 0:
                box(ax, cx, y, 1.0, 0.68, v if y > 1 else 2 * v, color=color, mono=True, size=18, bold=y < 1)
                arrow(ax, (cx + 0.5, y + 1.07), (cx + 0.5, y + 0.73), color=color)
            elif y > 1:
                label(ax, cx + 0.5, y + 0.34, "out", size=15, color=RED, bold=True)
    return fig
