"""Shared look and drawing helpers for the course diagrams.

Every diagram is drawn on a canvas measured in inches, so (0, 0) is the bottom
left corner and a canvas(10, 4) is ten units wide and four units high. A figure
is a function without arguments that returns a matplotlib Figure:

    @figure("intro_01_variables")
    def _():
        fig, ax = canvas(10, 3)
        box(ax, 1, 1, 2, 1, "25")
        return fig
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

# The five colours stay apart for readers with colour blindness, in every pair.
BLUE, AMBER, GREEN, RED, PURPLE, GREY = (
    "#416bcc", "#cf6f00", "#0d9a86", "#b0101a", "#7a3074", "#7d8590")
INK, WHITE = "#1c2025", "#ffffff"
# Pale fills that go with the strong colours above.
TINT = {BLUE: "#e8edf9", AMBER: "#fdeedd", GREEN: "#dff4f0", RED: "#fae5e4",
        PURPLE: "#f2e7f3", GREY: "#eff1f3", INK: "#e4e6e8", WHITE: "#ffffff"}
# Darker steps of the same colours, so that small text is easy to read on a projector.
TEXT = {BLUE: "#2f55b0", AMBER: "#a35500", GREEN: "#0a7263", RED: "#a20f18",
        PURPLE: "#6d2a68", GREY: "#5b626d"}
PALETTE = [BLUE, AMBER, GREEN, RED, PURPLE, GREY]


# The fonts come with the course, so the diagrams look the same on every computer.
FONTS = Path(__file__).resolve().parent.parent / "fonts"
for _file in sorted(FONTS.glob("*.ttf")):
    font_manager.fontManager.addfont(_file)
SANS = ["IBM Plex Sans", "DejaVu Sans"]
MONO = ["IBM Plex Mono", "DejaVu Sans Mono"]

STYLE = {
    "font.family": SANS, "font.size": 15, "text.color": INK,
    "axes.edgecolor": GREY, "axes.labelcolor": INK, "axes.titlesize": 17,
    "axes.titleweight": "bold", "axes.spines.top": False, "axes.spines.right": False,
    "axes.prop_cycle": plt.cycler(color=PALETTE), "axes.axisbelow": True,
    "xtick.color": INK, "ytick.color": INK, "grid.color": "#e3e6ea",
    "legend.frameon": False, "figure.facecolor": WHITE, "savefig.facecolor": WHITE,
}

REGISTRY: dict[str, object] = {}


def figure(name: str):
    """Register a drawing function under the name the notebooks refer to."""
    def register(func):
        if name in REGISTRY:
            raise ValueError(f"figure name used twice: {name}")
        REGISTRY[name] = func
        return func
    return register


def canvas(width: float = 10, height: float = 4):
    """An empty drawing area without axes, measured in inches."""
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    return fig, ax


def label(ax, x, y, text, size=16, color=INK, ha="center", va="center",
          bold=False, mono=False, **kw):
    return ax.text(x, y, text, fontsize=size, color=TEXT.get(color, color), ha=ha, va=va,
                   fontweight="bold" if bold else "normal",
                   fontfamily=MONO if mono else SANS, zorder=5, **kw)


def mono_width(text: str, size: float) -> float:
    """Width in inches of a piece of code, to place a box or an arrow after it."""
    return len(text) * size * 0.6 / 72


def box(ax, x, y, w, h, text="", color=BLUE, fill=None, size=16, mono=False,
        bold=False, text_color=INK, lw=2, dashed=False, radius=0.08):
    """A rounded box with its lower left corner at (x, y). fill=None: pale tint."""
    ax.add_patch(FancyBboxPatch(
        (x + radius, y + radius), w - 2 * radius, h - 2 * radius,
        boxstyle=f"round,pad={radius},rounding_size={radius}", linewidth=lw,
        edgecolor=color, facecolor=TINT.get(color, WHITE) if fill is None else fill,
        linestyle="--" if dashed else "-", zorder=2))
    if text != "":
        label(ax, x + w / 2, y + h / 2, str(text), size=size, color=text_color,
              mono=mono, bold=bold)


def arrow(ax, start, end, color=INK, lw=2.2, curve=0.0, dashed=False, head=16):
    """An arrow from start to end. curve bends it (try 0.3 or -0.3)."""
    ax.add_patch(FancyArrowPatch(
        start, end, arrowstyle="-|>", mutation_scale=head, linewidth=lw, color=color,
        linestyle="--" if dashed else "-", connectionstyle=f"arc3,rad={curve}",
        shrinkA=0, shrinkB=0, zorder=4))


def cells(ax, x, y, values, w=1.0, h=0.8, color=BLUE, highlight=(), hi_color=AMBER,
          size=16, mono=True, above=None, below=None):
    """A row of joined compartments (a list, an array). above/below: small labels."""
    for i, value in enumerate(values):
        c = hi_color if i in highlight else color
        box(ax, x + i * w, y, w * 0.96, h, value, color=c, size=size, mono=mono,
            bold=i in highlight)
        if above is not None and above[i] != "":
            label(ax, x + (i + 0.48) * w, y + h + 0.22, above[i], size=13, color=GREY, mono=True)
        if below is not None and below[i] != "":
            label(ax, x + (i + 0.48) * w, y - 0.24, below[i], size=13, color=GREY, mono=True)


def table(ax, x, y, header, rows, col_w=1.4, row_h=0.45, color=BLUE, size=13,
          hi_rows=(), hi_cols=(), hi_color=AMBER, row_colors=None):
    """A small table whose TOP left corner is (x, y). Returns (width, height)."""
    widths = list(col_w) if hasattr(col_w, "__len__") else [col_w] * len(header)
    left = [x + sum(widths[:j]) for j in range(len(widths))]
    for j, name in enumerate(header):
        ax.add_patch(plt.Rectangle((left[j], y - row_h), widths[j], row_h, facecolor=TEXT.get(color, color),
                                   edgecolor=WHITE, lw=1.5, zorder=2))
        label(ax, left[j] + widths[j] / 2, y - row_h / 2, name, size=size, color=WHITE, bold=True)
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            marked = i in hi_rows or j in hi_cols
            fill = TINT[hi_color] if marked else ("#f6f7f9" if i % 2 else WHITE)
            if row_colors is not None:
                fill = TINT[row_colors[i]]
            top = y - row_h * (i + 1)
            ax.add_patch(plt.Rectangle((left[j], top - row_h), widths[j], row_h,
                                       facecolor=fill, edgecolor="#d6dae0", lw=1, zorder=2))
            label(ax, left[j] + widths[j] / 2, top - row_h / 2, value, size=size,
                  bold=marked and row_colors is None)
    return sum(widths), row_h * (len(rows) + 1)
