"""Diagrams for introduction notebook 1, Welcome to Python."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, WHITE, arrow, box,
                     canvas, figure, label, mono_width)


@figure("intro_01_run")
def run_a_cell():
    fig, ax = canvas(10, 2.5)
    box(ax, 0.3, 0.75, 3.1, 1.1, 'print("Hello")', mono=True, size=17)
    label(ax, 1.85, 2.15, "code cell", color=BLUE, bold=True)
    arrow(ax, (3.6, 1.3), (6.2, 1.3), color=INK)
    box(ax, 4.05, 1.5, 1.7, 0.6, "Shift + Enter", color=GREY, size=14, bold=True)
    box(ax, 6.4, 0.75, 3.1, 1.1, "Hello", color=GREEN, mono=True, size=17)
    label(ax, 7.95, 2.15, "output", color=GREEN, bold=True)
    label(ax, 5, 0.3, "Python reads a cell from top to bottom, one line at a time.", size=15, color=GREY)
    return fig


@figure("intro_01_variables")
def variables():
    fig, ax = canvas(10, 3.1)
    for x, value, name, color in ((0.5, '"Alice"', "name", GREEN), (3.75, "25", "age", BLUE),
                                  (7.0, "1.70", "height", AMBER)):
        box(ax, x, 1.45, 2.5, 1.2, value, color=color, mono=True, size=22)
        ax.plot([x + 1.25, x + 1.25], [1.45, 1.05], color=color, lw=2.2)
        box(ax, x + 0.45, 0.45, 1.6, 0.6, name, color=color, fill=color, mono=True, size=17,
            text_color=WHITE, bold=True)
    return fig


@figure("intro_01_types")
def types():
    fig, ax = canvas(10, 2.9)
    rows = (("42", "int", "whole number", BLUE), ("19.99", "float", "decimal number", AMBER),
            ('"Berlin"', "str", "text", GREEN), ("True", "bool", "yes / no", PURPLE))
    for i, (value, name, meaning, color) in enumerate(rows):
        x = 0.25 + i * 2.42
        box(ax, x, 1.45, 2.2, 1.15, value, color=color, mono=True, size=20)
        label(ax, x + 1.1, 1.02, name, color=color, bold=True, mono=True, size=20)
        label(ax, x + 1.1, 0.5, meaning, size=15, color=GREY)
    return fig


@figure("intro_01_fstring")
def fstring():
    fig, ax = canvas(10, 3.2)
    before, inside, after = 'f"Coffee costs ', "{cost:.2f}", ' euros"'
    x = 1.0
    label(ax, x, 2.3, before, mono=True, size=22, ha="left")
    x += mono_width(before, 22)
    box(ax, x, 1.95, 2.1, 0.7, inside, color=AMBER, mono=True, size=22, bold=True)
    label(ax, x + 2.1, 2.3, after, mono=True, size=22, ha="left")
    arrow(ax, (1.1, 1.3), (1.08, 2.05), color=GREY)
    label(ax, 1.3, 1.1, "f before the quote", size=15, color=GREY)
    arrow(ax, (x + 0.2, 1.3), (x + 0.55, 1.93), color=AMBER)
    label(ax, x + 0.1, 1.1, "the variable", size=15, color=AMBER, bold=True)
    arrow(ax, (x + 2.1, 1.3), (x + 1.65, 1.93), color=AMBER)
    label(ax, x + 2.3, 1.1, "2 decimals", size=15, color=AMBER, bold=True)
    box(ax, 2.6, 0.12, 4.8, 0.6, "Coffee costs 2336.00 euros", color=GREEN, mono=True, size=17)
    return fig
