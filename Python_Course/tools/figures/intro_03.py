"""Diagrams for introduction notebook 3, Control Flow."""

from .common import (AMBER, BLUE, GREEN, GREY, PURPLE, RED, arrow, box,
                     canvas, cells, figure, label)


@figure("intro_03_decision")
def decision():
    fig, ax = canvas(10, 3.6)
    for y, question, result, color in ((2.6, "below 5 °C?", "winter coat", BLUE),
                                       (1.45, "below 15 °C?", "light jacket", AMBER)):
        box(ax, 1.6, y, 2.9, 0.75, question, color=GREY, size=17, bold=True)
        arrow(ax, (4.6, y + 0.37), (6.3, y + 0.37), color=GREEN)
        label(ax, 5.4, y + 0.6, "yes", size=15, color=GREEN, bold=True)
        box(ax, 6.4, y, 2.5, 0.75, result, color=color, size=17)
    for top, bottom in ((2.6, 2.25), (1.45, 1.1)):
        arrow(ax, (3.05, top - 0.02), (3.05, bottom), color=RED)
        label(ax, 3.4, (top + bottom) / 2 + 0.03, "no", size=15, color=RED, bold=True)
    box(ax, 1.6, 0.3, 2.9, 0.75, "everything else", color=GREY, size=17, bold=True)
    arrow(ax, (4.6, 0.67), (6.3, 0.67), color=GREEN)
    box(ax, 6.4, 0.3, 2.5, 0.75, "T-shirt", color=RED, size=17)
    for y, word in ((2.97, "if"), (1.82, "elif"), (0.67, "else")):
        label(ax, 1.35, y, word, mono=True, size=18, color=PURPLE, bold=True, ha="right")
    return fig


@figure("intro_03_indent")
def indentation():
    fig, ax = canvas(10, 2.6)
    box(ax, 0.82, 0.88, 3.5, 1.02, color=BLUE)
    lines = ("if temperature < 5:", '    print("Winter coat!")', '    print("And a scarf.")',
             'print("Have a nice day.")')
    for i, text in enumerate(lines):
        label(ax, 0.4, 2.15 - i * 0.5, text, mono=True, size=17, ha="left")
    label(ax, 4.9, 2.15, "a colon opens the block", size=15, ha="left", color=GREY)
    label(ax, 4.9, 1.4, "4 spaces: runs only if it is cold", size=15, ha="left", color=BLUE, bold=True)
    label(ax, 4.9, 0.65, "back to the left: always runs", size=15, ha="left", color=GREY)
    return fig


@figure("intro_03_for")
def for_loop():
    fig, ax = canvas(10, 3.1)
    label(ax, 0.3, 2.6, "cities", mono=True, size=17, ha="left", bold=True)
    cells(ax, 1.7, 2.2, ["Berlin", "Nairobi", "Osaka", "Lima"], w=1.95, h=0.75, size=17, highlight=(1,))
    arrow(ax, (4.6, 2.15), (4.6, 1.5), color=AMBER)
    label(ax, 4.85, 1.85, "city", mono=True, size=17, color=AMBER, bold=True, ha="left")
    box(ax, 2.6, 0.7, 4.0, 0.75, "Hello, Nairobi!", color=GREEN, mono=True, size=17)
    label(ax, 7.0, 1.07, "round 2 of 4", size=15, color=GREY, ha="left")
    label(ax, 5, 0.25, "The indented block runs once for every item, in order.", size=15, color=GREY)
    return fig


@figure("intro_03_accumulator")
def accumulator():
    fig, ax = canvas(10, 2.9)
    label(ax, 0.2, 2.2, "item", size=15, ha="left", color=GREY)
    label(ax, 0.2, 0.85, "total", mono=True, size=17, ha="left", bold=True)
    items, total = [8, 12, 6, 10, 15], 0
    box(ax, 1.25, 0.5, 1.1, 0.75, "0", color=GREY, mono=True, size=19)
    for i, item in enumerate(items):
        x = 2.85 + i * 1.42
        total += item
        last = i == len(items) - 1
        box(ax, x, 1.85, 1.0, 0.7, item, color=BLUE, mono=True, size=19)
        arrow(ax, (x + 0.5, 1.8), (x + 0.5, 1.3), color=BLUE)
        arrow(ax, (x - 0.4, 0.87), (x - 0.02, 0.87), color=GREY)
        box(ax, x, 0.5, 1.0, 0.75, total, color=GREEN if last else AMBER, mono=True, size=19, bold=last)
    label(ax, 5, 0.15, "Start at 0, add one item per round, use the result after the loop.", size=15, color=GREY)
    return fig


@figure("intro_03_while")
def while_loop():
    fig, ax = canvas(10, 3.0)
    box(ax, 0.5, 1.2, 3.0, 0.95, "balance < 1000 ?", color=PURPLE, mono=True, size=16, bold=True)
    arrow(ax, (3.6, 1.67), (5.0, 1.67), color=GREEN)
    label(ax, 4.25, 1.95, "True", size=15, color=GREEN, bold=True)
    box(ax, 5.1, 1.2, 3.6, 0.95, "balance += 150", color=BLUE, mono=True, size=16)
    arrow(ax, (6.9, 2.2), (2.0, 2.2), color=GREY, curve=0.16)
    label(ax, 4.45, 2.8, "check again", size=15, color=GREY)
    arrow(ax, (2.0, 1.15), (2.0, 0.65), color=RED)
    label(ax, 2.6, 0.92, "False", size=15, color=RED, bold=True)
    label(ax, 2.0, 0.4, "stop, and go on below the loop", size=15)
    label(ax, 6.9, 0.7, "This line must bring you closer to the stop.", size=15, color=BLUE, bold=True)
    return fig
