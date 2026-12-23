"""Diagrams for advanced notebook 10, Visualisation with Seaborn."""

import matplotlib.pyplot as plt

from .common import (AMBER, BLUE, GREEN, GREY, INK, TINT, WHITE, arrow, box, canvas,
                     figure, label)


def _row(ax, x, y, values, widths, h=0.42, fills=None, size=14, header=False):
    """One table row whose lower left corner is (x, y)."""
    for j, value in enumerate(values):
        fill = INK if header else (fills[j] if fills else WHITE)
        ax.add_patch(plt.Rectangle((x, y), widths[j], h, facecolor=fill,
                                   edgecolor=WHITE if header else "#d6dae0", lw=1.2, zorder=2))
        label(ax, x + widths[j] / 2, y + h / 2, value, size=size, bold=header,
              color=WHITE if header else INK)
        x += widths[j]


@figure("adv_10_long_wide")
def long_wide():
    fig, ax = canvas(10, 4.6)
    top = 3.5
    label(ax, 1.95, 4.3, "Wide: good for reading", size=17, bold=True)
    label(ax, 7.75, 4.3, "Long: good for seaborn", size=17, bold=True)

    widths = [1.1, 1.2, 1.2]
    _row(ax, 0.2, top, ["month", "Bergen", "Milan"], widths, header=True)
    wide = [("1", "8.7", "34.0"), ("2", "8.4", "35.3"), ("3", "7.2", "31.4")]
    for i, row in enumerate(wide):
        _row(ax, 0.2, top - 0.42 * (i + 1), row, widths, fills=[WHITE, TINT[BLUE], TINT[AMBER]])
    label(ax, 1.95, 1.75, "The cities are column names.", size=14, color=GREY)

    arrow(ax, (4.0, 2.85), (5.7, 2.85))
    label(ax, 4.85, 3.15, ".melt()", mono=True, size=17, bold=True)

    widths = [1.2, 1.3, 1.2]
    _row(ax, 5.9, top, ["month", "city", "pm25"], widths, header=True)
    rows = [(m, "Bergen", b) for m, b, _ in wide] + [(m, "Milan", s) for m, _, s in wide]
    for i, row in enumerate(rows):
        tint = TINT[BLUE] if row[1] == "Bergen" else TINT[AMBER]
        _row(ax, 5.9, top - 0.42 * (i + 1), row, widths, fills=[WHITE, tint, tint])
    for x, name in ((6.5, "x="), (7.75, "hue="), (9.0, "y=")):
        arrow(ax, (x, 0.5), (x, 0.9), color=GREEN, head=14)
        label(ax, x, 0.28, name, mono=True, size=17, bold=True, color=GREEN)
    return fig


@figure("adv_10_families")
def families():
    fig, ax = canvas(10, 5.0)
    columns = ((3.25, "One number:", "how is it spread?"),
               (5.75, "Two numbers:", "do they move together?"),
               (8.25, "Groups:", "how do they compare?"))
    for x, first, second in columns:
        label(ax, x, 4.72, first, size=16, bold=True)
        label(ax, x, 4.4, second, size=14, color=GREY)
        ax.plot([x - 1.0, x - 1.0, x + 1.0], [4.05, 2.75, 2.75], color=GREY, lw=1.5)

    # Icons: a histogram, a scatter plot, three box plots.
    for i, h in enumerate((0.25, 0.6, 1.05, 0.8, 0.45, 0.2)):
        ax.add_patch(plt.Rectangle((2.4 + i * 0.28, 2.77), 0.25, h, color=BLUE, zorder=2))
    xs = (5.0, 5.2, 5.35, 5.5, 5.7, 5.85, 6.0, 6.2, 6.35, 6.5)
    ys = (3.05, 2.95, 3.3, 3.15, 3.45, 3.25, 3.6, 3.5, 3.85, 3.7)
    ax.scatter(xs, ys, s=45, color=BLUE, zorder=3)
    for i, (low, q1, mid, q3, high) in enumerate(((2.85, 2.98, 3.1, 3.25, 3.4),
                                                  (2.95, 3.15, 3.32, 3.5, 3.7),
                                                  (3.1, 3.38, 3.6, 3.78, 3.98))):
        x = 7.65 + i * 0.6
        ax.plot([x, x], [low, high], color=INK, lw=1.5, zorder=1)
        ax.add_patch(plt.Rectangle((x - 0.18, q1), 0.36, q3 - q1, facecolor=BLUE,
                                   edgecolor=INK, lw=1.2, zorder=2))
        ax.plot([x - 0.18, x + 0.18], [mid, mid], color=WHITE, lw=2.2, zorder=3)

    label(ax, 0.2, 1.95, "one panel", size=16, bold=True, color=BLUE, ha="left")
    label(ax, 0.2, 1.62, "takes ax=", size=13, color=GREY, ha="left")
    label(ax, 0.2, 0.8, "many panels", size=16, bold=True, color=AMBER, ha="left")
    label(ax, 0.2, 0.47, "takes col=", size=13, color=GREY, ha="left")
    for x, one, many in ((3.25, "histplot", "displot"), (5.75, "scatterplot\nlineplot", "relplot"),
                         (8.25, "boxplot\nbarplot", "catplot")):
        box(ax, x - 1.12, 1.35, 2.24, 0.9, one, color=BLUE, mono=True, size=16)
        box(ax, x - 1.12, 0.2, 2.24, 0.9, many, color=AMBER, mono=True, size=17, bold=True)
    return fig
