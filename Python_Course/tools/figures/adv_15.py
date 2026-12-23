"""Diagrams for advanced notebook 15, the capstone project."""

from matplotlib.patches import Rectangle

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, figure, label)


@figure("adv_15_route")
def route():
    fig, ax = canvas(10, 2.3)
    steps = (("Brief", "What is asked?", BLUE), ("Data", "What do we have?", PURPLE),
             ("Explore", "What do we see?", AMBER), ("Decide", "Which city?", GREEN),
             ("Report", "Five sentences", INK))
    for i, (name, question, color) in enumerate(steps):
        x = 0.15 + i * 1.98
        box(ax, x, 0.95, 1.6, 0.95, name, color=color, fill=color, text_color=WHITE, bold=True, size=19)
        label(ax, x + 0.8, 0.5, question, size=14, color=GREY)
        if i < 4:
            arrow(ax, (x + 1.63, 1.42), (x + 1.95, 1.42), color=GREY)
    return fig


def _scale(ax, x, y, w, high, ok_from, ok_to, ticks):
    """A horizontal measuring scale from 0 to high with the allowed part in green."""
    def bar(start, end, color):
        ax.add_patch(Rectangle((x + start / high * w, y), (end - start) / high * w, 0.42,
                               facecolor=color, edgecolor=WHITE, lw=1.5, zorder=3))
    bar(0, high, TINT[RED])
    bar(ok_from, ok_to, GREEN)
    for tick in ticks:
        label(ax, x + tick / high * w, y - 0.25, str(tick), size=14)


@figure("adv_15_brief")
def brief():
    fig, ax = canvas(10, 4.4)
    for x, w, title, color in ((0.2, 2.7, "The question", BLUE), (3.15, 3.7, "Two rules", GREEN),
                               (7.1, 2.7, "The answer", AMBER)):
        box(ax, x, 0.2, w, 3.95, color=color, fill="#ffffff")
        label(ax, x + w / 2, 3.8, title, bold=True, size=18, color=color)
    label(ax, 1.55, 3.2, "Where do we hold the\nsummer school in July?", size=14)
    for i, city in enumerate(("New York", "Los Angeles", "Chicago", "Miami", "Seattle")):
        box(ax, 0.6, 2.3 - i * 0.46, 1.9, 0.4, city, color=BLUE, size=14, lw=1.2)
    label(ax, 3.4, 3.2, "Mean temperature in °C", size=15, ha="left", bold=True)
    _scale(ax, 3.45, 2.4, 3.1, 35, 18, 27, (0, 18, 27, 35))
    label(ax, 3.4, 1.45, "Rain in the month in mm", size=15, ha="left", bold=True)
    _scale(ax, 3.45, 0.65, 3.1, 200, 0, 90, (0, 90, 200))
    for i, (big, small) in enumerate((("1", "one city"), ("2", "the numbers\nbehind it"),
                                      ("3", "what the data\ncannot tell us"))):
        y = 3.05 - i * 0.98
        box(ax, 7.35, y - 0.3, 0.6, 0.6, big, color=AMBER, bold=True, size=16)
        label(ax, 8.15, y, small, size=15, ha="left")
    return fig


@figure("adv_15_summary")
def summary():
    fig, ax = canvas(10, 4.3)
    rows = (("Recommendation", "the city, in the first words", GREEN),
            ("Evidence", "two or three numbers with units", BLUE),
            ("Runner-up", "the second-best city", PURPLE),
            ("Turning point", "what would change the answer", AMBER),
            ("Limits", "what the data cannot tell us", RED))
    for i, (name, text, color) in enumerate(rows):
        y = 3.45 - i * 0.8
        box(ax, 0.9, y, 0.7, 0.66, str(i + 1), color=color, fill=color, text_color=WHITE, bold=True, size=18)
        box(ax, 1.75, y, 2.75, 0.66, name, color=color, bold=True, size=17)
        label(ax, 4.75, y + 0.33, text, ha="left", size=17)
    return fig
