"""Diagrams for introduction notebook 4, Functions."""

from .common import (AMBER, BLUE, GREEN, GREY, PURPLE, RED, WHITE, arrow, box, canvas,
                     figure, label)


@figure("intro_04_copies")
def copies():
    fig, ax = canvas(10, 2.7)
    for i, (code, result, color) in enumerate((("(68 - 32) * 5/9", "20.0", GREEN),
                                               ("(95 - 32) * 5/9", "35.0", GREEN),
                                               ("41 * 5/9", "22.8", RED))):
        y = 1.85 - i * 0.8
        label(ax, 0.4, y + 0.32, f"Station {'ABC'[i]}", size=16, ha="left", bold=True)
        box(ax, 1.9, y, 3.4, 0.65, code, color=color, mono=True, size=17)
        arrow(ax, (5.4, y + 0.32), (6.2, y + 0.32), color=GREY)
        box(ax, 6.3, y, 1.2, 0.65, result, color=color, mono=True, size=17, bold=True)
    label(ax, 7.8, 0.57, "never repaired,\nno error message", size=15, color=RED, ha="left", bold=True)
    return fig


@figure("intro_04_machine")
def machine():
    fig, ax = canvas(10, 3.0)
    box(ax, 0.3, 1.05, 1.5, 0.9, "68", color=BLUE, mono=True, size=22)
    label(ax, 1.05, 2.25, "argument", color=BLUE, bold=True)
    arrow(ax, (1.9, 1.5), (2.9, 1.5))
    box(ax, 3.0, 0.7, 4.0, 1.6, color=PURPLE)
    label(ax, 5.0, 1.85, "to_celsius", mono=True, size=20, color=PURPLE, bold=True)
    label(ax, 5.0, 1.2, "(fahrenheit - 32) * 5/9", mono=True, size=17)
    label(ax, 5.0, 2.6, "function", color=PURPLE, bold=True)
    arrow(ax, (7.1, 1.5), (8.1, 1.5))
    box(ax, 8.2, 1.05, 1.5, 0.9, "20.0", color=GREEN, mono=True, size=22)
    label(ax, 8.95, 2.25, "return value", color=GREEN, bold=True)
    label(ax, 5, 0.3, "Build it once, use it as often as you like, repair it in one place.", size=15, color=GREY)
    return fig


@figure("intro_04_anatomy")
def anatomy():
    fig, ax = canvas(10, 2.7)
    label(ax, 1.0, 1.65, "def", mono=True, size=22, ha="left", color=PURPLE, bold=True)
    label(ax, 1.75, 1.65, "to_celsius", mono=True, size=22, ha="left", color=BLUE, bold=True)
    label(ax, 3.59, 1.65, "(", mono=True, size=22, ha="left")
    label(ax, 3.77, 1.65, "fahrenheit", mono=True, size=22, ha="left", color=AMBER, bold=True)
    label(ax, 5.61, 1.65, "):", mono=True, size=22, ha="left")
    label(ax, 1.74, 1.05, "return", mono=True, size=22, ha="left", color=GREEN, bold=True)
    label(ax, 3.02, 1.05, "(fahrenheit - 32) * 5/9", mono=True, size=22, ha="left")
    for x, text, color, target in ((1.28, '"define"', PURPLE, 1.28), (2.65, "name", BLUE, 2.65),
                                   (4.7, "parameter", AMBER, 4.7)):
        label(ax, x, 2.45, text, size=15, color=color, bold=True)
        arrow(ax, (x, 2.28), (target, 1.87), color=color)
    arrow(ax, (2.4, 0.45), (2.4, 0.85), color=GREEN)
    label(ax, 2.6, 0.32, "the value that comes out", size=15, color=GREEN, bold=True, ha="left")
    return fig


@figure("intro_04_return")
def return_or_print():
    fig, ax = canvas(10, 3.6)
    for x, word, color, target, call, result in (
            (0.3, "print", RED, "the screen", "show_celsius", "None"),
            (5.2, "return", GREEN, "your code", "to_celsius", "20.0")):
        box(ax, x, 0.3, 4.5, 3.05, color=color)
        label(ax, x + 2.25, 2.95, f"a function with {word}", size=17, color=color, bold=True)
        box(ax, x + 0.25, 1.85, 1.5, 0.7, "20.0", color=color, fill=WHITE, mono=True, size=18)
        arrow(ax, (x + 1.85, 2.2), (x + 2.6, 2.2), color=color)
        label(ax, x + 3.45, 2.2, target, size=17, bold=True)
        label(ax, x + 2.25, 1.3, f"x = {call}(68)", mono=True, size=16)
        label(ax, x + 2.25, 0.75, f"x is {result}", mono=True, size=16, bold=True)
    return fig
