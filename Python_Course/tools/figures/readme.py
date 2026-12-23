"""Pictures for the README files: the banner and the map of the course."""

import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, TEXT, TINT, WHITE, arrow, box,
                     canvas, figure, label)

NIGHT, PALE = "#1d2c5e", "#c5d1f1"


def card(ax, x, y, size, caption):
    """A white tile with a caption below it."""
    ax.add_patch(FancyBboxPatch((x + 0.1, y + 0.1), size - 0.2, size - 0.2, lw=0, facecolor=WHITE,
                                boxstyle="round,pad=0.1,rounding_size=0.13", zorder=2))
    label(ax, x + size / 2, y - 0.27, caption, size=15, color=PALE)


@figure("readme_banner")
def banner():
    fig, ax = canvas(13, 3.1)
    ax.add_patch(Rectangle((-0.1, -0.1), 13.2, 3.3, lw=0, facecolor=NIGHT, zorder=0))
    label(ax, 0.5, 2.18, "Python for Data Science", size=36, color=WHITE, bold=True, ha="left")
    label(ax, 0.52, 1.42, "From the first line of code", size=19, color=PALE, ha="left")
    label(ax, 0.52, 1.0, "to a first neural network", size=19, color=PALE, ha="left")

    size, y, left = 1.42, 1.02, [6.49 + 1.53 * i for i in range(4)]
    for x, name in zip(left, ("code", "data", "charts", "models")):
        card(ax, x, y, size, name)
    # 1: four lines of a program, the second and the third are indented
    lines = [(0, ((0.34, PURPLE), (0.5, INK))), (0.2, ((0.74, BLUE),)), (0.2, ((0.36, GREEN), (0.34, AMBER))),
             (0, ((0.62, INK),))]
    for k, (indent, parts) in enumerate(lines):
        at = left[0] + 0.21 + indent
        for width, colour in parts:
            ax.plot([at + 0.05, at + width - 0.05], [y + 1.13 - 0.28 * k] * 2, color=colour,
                    lw=7, solid_capstyle="round", zorder=4)
            at += width + 0.06
    # 2: a table
    for i in range(4):
        for j in range(3):
            colour = TEXT[BLUE] if i == 0 else TINT[AMBER] if i == 2 else TINT[BLUE]
            ax.add_patch(FancyBboxPatch((left[1] + 0.18 + 0.36 * j, y + 1.0 - 0.27 * i), 0.31, 0.21, lw=0,
                                        facecolor=colour, boxstyle="round,pad=0,rounding_size=0.03", zorder=4))
    # 3: points with a line
    rng = np.random.default_rng(4)
    u = np.linspace(0.08, 0.92, 13)
    v = 0.14 + 0.7 * u + rng.normal(0, 0.085, len(u))
    ax.plot([left[2] + 0.2, left[2] + 0.2, left[2] + 1.24], [y + 1.22, y + 0.2, y + 0.2], color=GREY, lw=1.6, zorder=3)
    ax.plot(left[2] + 0.2 + 1.02 * u, y + 0.2 + 1.0 * v, "o", color=BLUE, ms=6.5, mec=WHITE, mew=0.8, zorder=5)
    ax.plot(left[2] + 0.2 + 1.02 * u[[0, -1]], y + 0.2 + 1.0 * (0.14 + 0.7 * u[[0, -1]]), color=AMBER, lw=3, zorder=4)
    # 4: a small neural network
    layers = [(0.24, 3, BLUE), (0.71, 4, GREEN), (1.18, 1, AMBER)]
    dots = [[(left[3] + dx, y + size / 2 + (k - (n - 1) / 2) * 0.32) for k in range(n)] for dx, n, _ in layers]
    for a, b in zip(dots, dots[1:]):
        for p in a:
            for q in b:
                ax.plot(*zip(p, q), color="#c3c9d2", lw=1.1, zorder=3)
    for group, (_, _, colour) in zip(dots, layers):
        for p in group:
            ax.add_patch(Circle(p, 0.095, facecolor=colour, edgecolor=WHITE, lw=1.2, zorder=5))
    return fig


@figure("readme_map")
def course_map():
    fig, ax = canvas(13, 4.35)
    parts = [
        ("Introduction", "notebooks 1 to 5", BLUE, ["variables and types", "lists, dictionaries", "decisions, loops", "functions", "a first table"]),
        ("Python core", "advanced 1 to 5", GREEN, ["types in depth", "loops and errors", "slicing", "nested data", "modules"]),
        ("Data and charts", "advanced 6 to 11", AMBER, ["NumPy", "pandas", "data cleaning", "Matplotlib, Seaborn", "exploring data"]),
        ("Machine learning", "advanced 12 to 15", PURPLE, ["training and testing", "scikit-learn", "PyTorch", "a complete project"]),
    ]
    w, gap = 2.72, 0.5
    for k, (name, which, colour, topics) in enumerate(parts):
        x = 0.31 + k * (w + gap)
        box(ax, x, 1.15, w, 3.0, "", color=colour)
        ax.add_patch(FancyBboxPatch((x + 0.08, 3.28), w - 0.16, 0.79, lw=0, facecolor=TEXT[colour],
                                    boxstyle="round,pad=0,rounding_size=0.06", zorder=3))
        label(ax, x + w / 2, 3.83, name, size=17, color=WHITE, bold=True)
        label(ax, x + w / 2, 3.49, which, size=13, color=WHITE)
        for i, topic in enumerate(topics):
            label(ax, x + w / 2, 2.98 - 0.36 * i, topic, size=14.5)
        if k < 3:
            arrow(ax, (x + w + 0.06, 2.65), (x + w + gap - 0.06, 2.65), color=GREY, lw=2.6)
        arrow(ax, (x + w / 2, 1.1), (x + w / 2, 0.72), color=GREY, lw=2)
        box(ax, x + 0.5, 0.15, w - 1.0, 0.52, f"Review {k + 1}", color=colour, fill=WHITE, size=15, bold=True)
    return fig
