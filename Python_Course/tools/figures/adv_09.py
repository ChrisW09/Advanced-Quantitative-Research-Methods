"""Diagrams for advanced notebook 9, visualisation with matplotlib."""

import numpy as np

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, figure, label, plt)


def inset(fig, x, y, w, h):
    """Real axes inside a canvas, placed in inches from the lower left corner."""
    width, height = fig.get_size_inches()
    ax = fig.add_axes([x / width, y / height, w / width, h / height], zorder=3)
    ax.patch.set_facecolor(WHITE)
    return ax


@figure("adv_09_anatomy")
def anatomy():
    fig, back = canvas(10, 5.3)
    box(back, 0.12, 0.12, 9.76, 5.06, color=GREY, fill="#f6f7f9", dashed=True)
    label(back, 0.38, 4.85, "Figure: the whole sheet", size=17, bold=True, color="#5b626d", ha="left")

    plot = inset(fig, 3.2, 1.25, 3.9, 2.75)
    years = np.arange(2018, 2026)
    plot.plot(years, [68, 75, 90, 82, 95, 115, 130, 145], color=BLUE, lw=3, marker="o", label="online")
    plot.plot(years, [60, 61, 40, 48, 58, 62, 63, 65], color=AMBER, lw=3, marker="o", label="shops")
    plot.set(ylim=(0, 160), xticks=[2018, 2020, 2022, 2024])
    plot.set_title("Online sales have doubled", fontsize=16)
    plot.set_xlabel("year", fontsize=15)
    plot.set_ylabel("sales (million €)", fontsize=15)
    plot.tick_params(labelsize=13)
    plot.legend(fontsize=13, loc="lower right", ncol=2)
    plot.grid(True)
    for spine in plot.spines.values():
        spine.set(visible=True, color=BLUE, lw=2.2)

    # A second, transparent layer: the notes and arrows lie on top of the plot.
    ax = fig.add_axes([0, 0, 1, 1], zorder=4)
    ax.set(xlim=(0, 10), ylim=(0, 5.3))
    ax.axis("off")
    notes = ((1.3, 3.95, "title", "ax.set_title()", (2.1, 4.1), (3.62, 4.2)),
             (1.3, 2.5, "axis label", "ax.set_ylabel()", (2.15, 2.65), (2.5, 2.65)),
             (1.3, 0.95, "axis label", "ax.set_xlabel()", (2.2, 0.98), (4.85, 0.83)),
             (8.6, 3.75, "line", "ax.plot()", (7.95, 3.83), (7.0, 3.76)),
             (8.6, 2.55, "legend", "ax.legend()", (7.85, 2.55), (6.75, 1.72)))
    for x, y, name, code, start, end in notes:
        label(ax, x, y + 0.17, name, size=16, bold=True)
        label(ax, x, y - 0.15, code, size=13, mono=True, color="#5b626d")
        arrow(ax, start, end, color=INK, lw=1.6, head=13)
    label(ax, 8.6, 1.25, "Axes: one plot area\nwith its data", size=16, bold=True, color=BLUE)
    arrow(ax, (7.5, 1.3), (7.16, 1.42), color=BLUE, lw=2, head=14)
    return fig


@figure("adv_09_gallery")
def gallery():
    fig, ax = canvas(10, 6.4)
    rng = np.random.default_rng(3)
    panels = (("How does it change over time?", "line", "ax.plot()", BLUE),
              ("Are two numbers related?", "scatter plot", "ax.scatter()", AMBER),
              ("Which category is larger?", "bar chart", "ax.barh()", GREEN),
              ("How are the values distributed?", "histogram", "ax.hist()", PURPLE),
              ("How do groups differ?", "box plot", "ax.boxplot()", RED),
              ("What does a matrix look like?", "heatmap", "ax.imshow()", INK))
    for i, (question, name, code, color) in enumerate(panels):
        x, y = 0.2 + (i % 3) * 3.27, 3.35 - (i // 3) * 3.2
        box(ax, x, y, 3.07, 2.95, color=color, fill=WHITE, lw=1.8)
        label(ax, x + 1.53, y + 2.68, question, size=13.5, bold=True, color=color)
        label(ax, x + 0.15, y + 0.23, name, size=14, bold=True, ha="left")
        label(ax, x + 2.92, y + 0.23, code, size=12, mono=True, color="#5b626d", ha="right")
        p = inset(fig, x + 0.35, y + 0.55, 2.4, 1.8)
        p.tick_params(labelbottom=False, labelleft=False, length=0)
        if i == 0:
            p.plot([3, 3.4, 3.2, 4.1, 4.6, 4.4, 5.3], color=color, lw=3, marker="o")
            p.set_ylim(2.4, 5.9)
        elif i == 1:
            a = rng.uniform(0, 10, 35)
            p.scatter(a, a + rng.normal(0, 1.6, 35), color=color, s=34, alpha=0.75)
        elif i == 2:
            p.barh(range(4), [2.2, 3.1, 4.3, 5.6], color=color, height=0.65)
        elif i == 3:
            p.hist(rng.normal(0, 1, 400), bins=13, color=color, edgecolor=WHITE)
        elif i == 4:
            parts = p.boxplot([rng.normal(m, s, 60) for m, s in ((5, 1), (7, 1.4), (6, 0.7))], widths=0.5,
                              patch_artist=True, medianprops={"color": INK, "lw": 2}, showfliers=False)
            for patch in parts["boxes"]:
                patch.set(facecolor=TINT[color], edgecolor=color, lw=1.8)
        else:
            m = np.array([[1, .7, -.2, .1], [.7, 1, -.4, 0], [-.2, -.4, 1, .5], [.1, 0, .5, 1]])
            p.imshow(m, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
    return fig


@figure("adv_09_grid")
def grid():
    fig, ax = canvas(10, 3.7)
    label(ax, 0.3, 2.35, "fig, axes = plt.subplots(2, 2)", mono=True, size=15.5, bold=True, ha="left")
    label(ax, 0.3, 1.75, "axes[row, column]", mono=True, size=15.5, ha="left", color=BLUE, bold=True)
    label(ax, 0.3, 1.25, "Counting starts at 0.", size=16, ha="left", color=GREY)
    x0 = 5.35
    box(ax, x0 - 0.1, 0.15, 4.55, 2.85, color=GREY, fill="#f6f7f9", dashed=True)
    for j in range(2):
        label(ax, x0 + 1.12 + j * 2.2, 3.28, f"column {j}", size=15, color=GREY, bold=True)
    for i in range(2):
        label(ax, x0 - 0.22, 2.3 - i * 1.35, f"row {i}", size=15, color=GREY, bold=True, ha="right")
        for j in range(2):
            box(ax, x0 + 0.08 + j * 2.2, 1.7 - i * 1.35, 2.05, 1.15, f"axes[{i}, {j}]",
                color=BLUE, mono=True, size=17, bold=True)
    return fig


@figure("adv_09_boxplot")
def boxplot():
    fig, ax = canvas(10, 4.6)
    x, w = 4.4, 1.3
    low, q1, median, q3, high, far = 0.45, 1.35, 1.95, 2.75, 3.55, 4.25
    ax.plot([x, x], [low, q1], color=INK, lw=2)
    ax.plot([x, x], [q3, high], color=INK, lw=2)
    for y in (low, high):
        ax.plot([x - 0.35, x + 0.35], [y, y], color=INK, lw=2)
    ax.add_patch(plt.Rectangle((x - w / 2, q1), w, q3 - q1, facecolor=TINT[BLUE], edgecolor=BLUE, lw=2.2, zorder=2))
    ax.plot([x - w / 2, x + w / 2], [median, median], color=AMBER, lw=4, zorder=3, solid_capstyle="butt")
    ax.scatter([x], [far], s=90, color=RED, zorder=3)
    notes = ((far, 0.15, "far from the box (over 1.5 × IQR): check it", RED),
             (high, 0.45, "largest value that is not far away", INK), (q3, w / 2 + 0.1, "75 % of the values are below", BLUE),
             (median, w / 2 + 0.1, "median: half of the values are below", AMBER),
             (q1, w / 2 + 0.1, "25 % of the values are below", BLUE), (low, 0.45, "smallest value that is not far away", INK))
    for y, gap, text, color in notes:
        ax.plot([x + gap, 5.35], [y, y], color=color, lw=1.2, ls=":")
        label(ax, 5.45, y, text, size=15.5, color=color, ha="left", bold=color != INK)
    ax.plot([3.45, 3.3, 3.3, 3.45], [q1, q1, q3, q3], color=BLUE, lw=2.2)
    label(ax, 3.15, (q1 + q3) / 2, "the box holds the\nmiddle 50 %\n(IQR)", size=16, color=BLUE, bold=True, ha="right")
    return fig
