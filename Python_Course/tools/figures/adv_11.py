"""Diagrams for advanced notebook 11, Exploratory Data Analysis."""

import matplotlib.pyplot as plt
import numpy as np

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, arrow, box, canvas, figure,
                     label)


@figure("adv_11_checklist")
def checklist():
    fig, ax = canvas(10, 4.5)
    w, h = 2.2, 1.2

    def step(x, y, number, name, tool, color, mono=True, size=13):
        box(ax, x, y, w, h, color=color)
        label(ax, x + w / 2, y + 0.8, f"{number}  {name}", size=16, bold=True)
        label(ax, x + w / 2, y + 0.35, tool, size=size, mono=mono, color=INK)

    label(ax, 0.2, 4.2, "Facts about the table", size=16, bold=True, color=BLUE, ha="left")
    xs = [0.2 + i * 2.47 for i in range(4)]
    step(xs[0], 2.7, 1, "Source", "one row = ?", BLUE, mono=False)
    step(xs[1], 2.7, 2, "Structure", ".shape .dtypes", BLUE)
    step(xs[2], 2.7, 3, "Sanity", ".isna() .describe()", BLUE, size=12)

    label(ax, xs[1], 1.8, "Questions to the data", size=16, bold=True, color=AMBER, ha="left")
    step(xs[0], 0.3, 4, "One column", "histogram", AMBER, mono=False)
    step(xs[1], 0.3, 5, "Two columns", "scatter plot", AMBER, mono=False)
    step(xs[2], 0.3, 6, "By group", ".groupby()", AMBER)
    step(xs[3], 0.3, 7, "Write it down", "three sentences", GREEN, mono=False)

    for y in (3.3, 0.9):
        for i in range(3 if y < 1 else 2):
            arrow(ax, (xs[i] + w + 0.02, y), (xs[i + 1] - 0.02, y), head=13)
    ax.plot([xs[2] + w, 8.7, 8.7, 1.3, 1.3], [3.3, 3.3, 2.2, 2.2, 1.9], color=INK, lw=2.2, zorder=1)
    arrow(ax, (1.3, 1.95), (1.3, 1.52), head=13)
    return fig


def _with_r(r, n=45, seed=3):
    """Points whose correlation is exactly r."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    e = rng.normal(size=n)
    x = (x - x.mean()) / x.std()
    e = e - e.mean() - x * (e @ x) / n
    return x, r * x + np.sqrt(1 - r**2) * e / e.std()


@figure("adv_11_corr")
def correlation():
    fig, axes = plt.subplots(1, 4, figsize=(10, 3.7))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.68, bottom=0.14, wspace=0.12)

    x_curve = np.linspace(-1, 1, 30)
    y_curve = x_curve**2 + 0.04 * np.cos(np.arange(30) * 2.4)
    x_out, y_out = _with_r(0.0, n=20, seed=8)
    x_out, y_out = np.append(x_out, 9), np.append(y_out, 9)
    panels = (_with_r(0.9) + (BLUE, "strong, rising"), _with_r(-0.6) + (BLUE, "medium, falling"),
              (x_curve, y_curve, AMBER, "a curve"), (x_out, y_out, AMBER, "one extreme point"))
    for ax, (x, y, color, text) in zip(axes, panels):
        r = np.corrcoef(x, y)[0, 1]
        ax.scatter(x, y, color=color, s=26, zorder=3)
        ax.set_title(f"r = {r:+.1f}".replace("-", "\u2212") if abs(r) > 0.05 else "r = 0.0", fontsize=18, pad=8)
        ax.set_xlabel(text, fontsize=15)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.margins(0.12)
    for left, right, text, color in ((0.02, 0.485, "r says how well a straight line fits", BLUE),
                                     (0.515, 0.98, "r can mislead: always look", AMBER)):
        fig.text((left + right) / 2, 0.92, text, ha="center", fontsize=16, color=color,
                 fontweight="bold")
        fig.add_artist(plt.Line2D([left, right], [0.86, 0.86], color=color, lw=2))
    return fig


@figure("adv_11_simpson")
def simpson():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.0), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.05, right=0.98, top=0.86, bottom=0.1, wspace=0.08)
    rng = np.random.default_rng(1)
    groups = []
    for cx, cy, color in ((1.5, 7.0, PURPLE), (4.2, 5.0, AMBER), (6.9, 3.0, BLUE)):
        x = cx + rng.uniform(-1.3, 1.3, 26)
        groups.append((x, cy + 0.85 * (x - cx) + rng.normal(0, 0.45, 26), color))
    all_x = np.concatenate([g[0] for g in groups])
    all_y = np.concatenate([g[1] for g in groups])

    def line(ax, x, y, **kw):
        ends = np.array([x.min(), x.max()])
        ax.plot(ends, np.polyval(np.polyfit(x, y, 1), ends), **kw)

    axes[0].scatter(all_x, all_y, color=GREY, s=34, alpha=0.8)
    line(axes[0], all_x, all_y, color=RED, lw=4)
    axes[0].set_title("All points together: falling", color=RED)
    for x, y, color in groups:
        axes[1].scatter(x, y, color=color, s=34, alpha=0.55)
        line(axes[1], x, y, color=color, lw=4)
    axes[1].set_title("Inside every group: rising", color=GREEN)
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("x")
    axes[0].set_ylabel("y")
    return fig
