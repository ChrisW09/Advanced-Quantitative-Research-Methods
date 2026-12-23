"""Diagrams for advanced notebook 7, pandas essentials."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, figure, label, plt, table)

ROW_H = 0.5
BY_SCORE = (("Diana", "35", "94.3"), ("Bob", "30", "91.0"), ("Alice", "25", "87.5"),
            ("Frank", "41", "82.1"), ("Charlie", "27", "79.2"), ("Eve", "22", "68.7"))


def bracket(ax, start, end, color=GREY, tick=0.12):
    """A straight bracket from start to end. A negative tick points the other way."""
    (x0, y0), (x1, y1) = start, end
    if x0 == x1:
        xs, ys = [x0 + tick, x0, x0, x0 + tick], [y0, y0, y1, y1]
    else:
        xs, ys = [x0, x0, x1, x1], [y0 + tick, y0, y0, y0 + tick]
    ax.plot(xs, ys, color=color, lw=2.2, zorder=4)


def by_score_table(ax, x, top, colors):
    """The students, sorted by score: positions, then the index (grey) and two columns.

    colors: the row colour for each marked position, e.g. {0: BLUE}.
    """
    table(ax, x, top, ("name", "age", "score"), [("", *rest) for _, *rest in BY_SCORE],
          col_w=(1.35, 0.85, 0.95), row_h=ROW_H, size=14,
          row_colors=[colors.get(i, WHITE) for i in range(len(BY_SCORE))])
    label(ax, x - 0.12, top - 0.25, "position", size=13, color=GREY, ha="right")
    for i, (name, *_) in enumerate(BY_SCORE):
        y = top - ROW_H * (i + 1)
        label(ax, x - 0.28, y - ROW_H / 2, str(i), size=15, color=GREY, mono=True)
        fill = colors.get(i, GREY)
        ax.add_patch(plt.Rectangle((x, y - ROW_H), 1.35, ROW_H, facecolor=TINT[fill],
                                   edgecolor="#d6dae0", lw=1, zorder=3))
        label(ax, x + 0.675, y - ROW_H / 2, name, size=14, bold=True)


@figure("adv_07_anatomy")
def anatomy():
    fig, ax = canvas(10, 4.4)
    x, top, h = 2.35, 3.45, 0.55
    header = ("name", "age", "score", "city")
    rows = (("Alice", "25", "87.5", "Berlin"), ("Bob", "30", "91.0", "Munich"),
            ("Charlie", "27", "79.2", "Hamburg"), ("Diana", "35", "94.3", "Berlin"))
    table(ax, x, top, header, rows, col_w=1.4, row_h=h, size=15, hi_cols=(2,))
    for i in range(4):
        ax.add_patch(plt.Rectangle((x - 0.7, top - h * (i + 2)), 0.7, h, facecolor=TINT[GREY],
                                   edgecolor="#d6dae0", lw=1, zorder=2))
        label(ax, x - 0.35, top - h * (i + 1.5), str(i), size=15, bold=True, color="#5b626d")
    # columns
    bracket(ax, (x, top + 0.2), (x + 5.6, top + 0.2), color=BLUE, tick=-0.12)
    label(ax, x + 2.8, top + 0.52, "columns: the names of the variables", size=16, color=BLUE, bold=True)
    # index
    bracket(ax, (1.45, top - h), (1.45, top - 5 * h), color=GREY)
    label(ax, 0.72, top - 3 * h, "index:\nthe row\nlabels", size=16, color="#5b626d", bold=True)
    # one row
    arrow(ax, (8.5, top - 2.5 * h), (8.02, top - 2.5 * h), color=GREEN)
    label(ax, 8.6, top - 2.5 * h, "one row =\none person", size=16, color=GREEN, bold=True, ha="left")
    # one Series
    arrow(ax, (x + 3.5, 0.45), (x + 3.5, 0.66), color=AMBER)
    label(ax, x + 3.5, 0.26, "one column = a Series", size=16, color=AMBER, bold=True)
    return fig


@figure("adv_07_loc_iloc")
def loc_iloc():
    fig, ax = canvas(10, 4.5)
    x, top = 3.6, 3.95
    label(ax, x + 1.58, 4.22, "by_score: the highest score first", size=15, color=GREY)
    by_score_table(ax, x, top, {2: AMBER, 4: BLUE})
    y = top - ROW_H * 3.5
    box(ax, 0.3, y - 0.33, 1.9, 0.66, ".iloc[2]", color=AMBER, mono=True, size=18, bold=True)
    arrow(ax, (2.25, y), (3.1, y), color=AMBER)
    label(ax, 1.25, y - 0.5, "by position:\nthe third row,\nwhoever that is", size=15, color=AMBER, va="top")
    y = top - ROW_H * 5.5
    box(ax, 7.35, y - 0.33, 2.45, 0.66, '.loc["Charlie"]', color=BLUE, mono=True, size=16, bold=True)
    arrow(ax, (7.3, y), (6.82, y), color=BLUE)
    label(ax, 8.57, y + 0.45, "by label:\nalways Charlie,\nin any sort order", size=15, color=BLUE, va="bottom")
    return fig


@figure("adv_07_slices")
def slices():
    fig, ax = canvas(10, 4.5)
    for x, code, color, rows, note in (
            (1.1, '.loc["Diana":"Alice"]', BLUE, (0, 1, 2), "the end is included: 3 rows"),
            (6.0, ".iloc[0:2]", AMBER, (0, 1), "the end is excluded: 2 rows")):
        label(ax, x + 1.58, 4.2, code, mono=True, size=18, color=color, bold=True)
        by_score_table(ax, x, 3.9, dict.fromkeys(rows, color))
        bracket(ax, (x + 3.35, 3.9 - ROW_H), (x + 3.35, 3.9 - ROW_H * (len(rows) + 1)), color=color, tick=-0.12)
        label(ax, x + 1.58, 0.17, note, size=15, color=color, bold=True)
    return fig


@figure("adv_07_mask")
def mask():
    fig, ax = canvas(10, 4.3)
    rows = (("Alice", "87.5"), ("Bob", "91.0"), ("Charlie", "79.2"), ("Diana", "94.3"),
            ("Eve", "68.7"), ("Frank", "82.1"))
    keep = [float(score) > 85 for _, score in rows]
    top = 3.65
    colors = [GREEN if k else WHITE for k in keep]
    table(ax, 0.3, top, ("name", "score"), rows, col_w=(1.35, 1.05), row_h=ROW_H, size=14, row_colors=colors)
    label(ax, 1.5, top + 0.3, "df", mono=True, size=17, bold=True, color=BLUE)
    arrow(ax, (2.85, 2.0), (3.75, 2.0))
    label(ax, 4.7, top + 0.3, 'df["score"] > 85', mono=True, size=17, bold=True, color=PURPLE)
    table(ax, 3.95, top, ("mask",), [(str(k),) for k in keep], col_w=1.5, row_h=ROW_H, size=14,
          color=PURPLE, row_colors=[GREEN if k else RED for k in keep])
    arrow(ax, (5.65, 2.0), (6.7, 2.0))
    label(ax, 8.2, top + 0.3, "df[mask]", mono=True, size=17, bold=True, color=GREEN)
    table(ax, 6.95, top, ("name", "score"), [r for r, k in zip(rows, keep) if k],
          col_w=(1.4, 1.1), row_h=ROW_H, size=14, color=GREEN)
    label(ax, 8.2, 1.15, "Only the rows with\nTrue are kept.", size=15, color=GREY)
    return fig


@figure("adv_07_groupby")
def groupby():
    fig, ax = canvas(10, 4.6)
    colors = {"Berlin": BLUE, "Munich": AMBER, "Hamburg": GREEN}
    data = (("Berlin", "87.5"), ("Munich", "91.0"), ("Hamburg", "79.2"),
            ("Berlin", "94.3"), ("Munich", "68.7"), ("Hamburg", "82.1"))
    for x, step, name in ((3.95, "1", "split"), (6.15, "2", "apply mean()"), (8.75, "3", "combine")):
        ax.add_patch(plt.Circle((x - 0.95 if step == "2" else x - 0.62, 4.28), 0.19, color=INK, zorder=3))
        label(ax, x - 0.95 if step == "2" else x - 0.62, 4.27, step, size=14, color=WHITE, bold=True)
        label(ax, x - 0.65 if step == "2" else x - 0.32, 4.28, name, size=16, bold=True, ha="left")
    table(ax, 0.2, 3.75, ("city", "score"), data, col_w=(1.2, 0.95), row_h=ROW_H, size=14,
          color=INK, row_colors=[colors[c] for c, _ in data])
    means = {"Berlin": "90.90", "Hamburg": "80.65", "Munich": "79.85"}
    for y, (city, mean) in zip((3.75, 2.35, 0.95), means.items()):
        color = colors[city]
        rows = [(c, s) for c, s in data if c == city]
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                ax.add_patch(plt.Rectangle((3.2 + (0, 1.2)[j], y - 0.45 * (i + 1)), (1.2, 0.95)[j], 0.45,
                                           facecolor=TINT[color], edgecolor="#d6dae0", lw=1, zorder=2))
                label(ax, 3.2 + (0.6, 1.675)[j], y - 0.45 * (i + 0.5), value, size=14)
        mid = y - 0.45
        arrow(ax, (2.45, 2.0 + (mid - 2.0) * 0.35), (3.1, mid), color=color)
        arrow(ax, (5.45, mid), (5.95, mid), color=color)
        box(ax, 6.0, mid - 0.32, 1.15, 0.64, mean, color=color, size=16, bold=True)
        arrow(ax, (7.2, mid), (7.75, 2.0 + (mid - 2.0) * 0.35), color=color)
    table(ax, 7.85, 2.95, ("city", "score"), list(means.items()), col_w=(1.15, 0.85), row_h=ROW_H, size=14,
          color=INK, row_colors=[colors[c] for c in means])
    return fig
