"""Diagrams for advanced notebook 5, Functions and Modules."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE, arrow, box,
                     canvas, figure, label, mono_width)


@figure("adv_05_why")
def why_functions():
    fig, ax = canvas(10, 3.7)
    label(ax, 2.3, 3.4, "copy and paste", color=INK, bold=True)
    label(ax, 7.5, 3.4, "one function", color=INK, bold=True)
    for i, (sensor, limit, old) in enumerate((("sensor A", "x <= 45", False), ("sensor B", "x <= 45", False),
                                              ("sensor C", "x <= 60", True))):
        y = 2.3 - i * 0.85
        box(ax, 0.2, y, 1.4, 0.62, sensor, color=GREY, size=15)
        arrow(ax, (1.65, y + 0.31), (2.05, y + 0.31), color=GREY)
        box(ax, 2.1, y, 2.0, 0.62, limit, color=RED if old else GREEN, mono=True, bold=old)
        box(ax, 5.3, y, 1.4, 0.62, sensor, color=GREY, size=15)
        arrow(ax, (6.75, y + 0.31), (7.4, 1.76 + (1 - i) * 0.22), color=GREY)
    ax.plot([4.75, 4.75], [0.25, 3.55], color="#d6dae0", lw=1.5)
    label(ax, 2.3, 0.28, "One copy was forgotten: a wrong result", color=RED, size=14, bold=True)
    box(ax, 7.45, 1.3, 2.35, 0.95, "", color=GREEN)
    label(ax, 8.62, 1.98, "clean_mean()", mono=True, bold=True, size=15)
    label(ax, 8.62, 1.6, "x <= 45", mono=True, size=15)
    label(ax, 7.5, 0.28, "One place to change", color=GREEN, size=14, bold=True)
    return fig


@figure("adv_05_machine")
def machine():
    fig, ax = canvas(10, 2.95)
    label(ax, 1.35, 2.7, "input", color=BLUE, bold=True)
    label(ax, 5.0, 2.7, "function", color=INK, bold=True)
    label(ax, 8.65, 2.7, "output", color=GREEN, bold=True)
    box(ax, 0.3, 1.15, 2.1, 0.9, "[3, 5, 10]", color=BLUE, mono=True, size=18)
    arrow(ax, (2.5, 1.6), (3.1, 1.6), color=INK, lw=3)
    box(ax, 3.2, 0.7, 3.6, 1.8, "", color=GREY, lw=3)
    label(ax, 5.0, 2.05, "average(values)", mono=True, bold=True, size=18)
    label(ax, 5.0, 1.5, "add up the values,", size=15)
    label(ax, 5.0, 1.15, "divide by how many", size=15)
    arrow(ax, (6.9, 1.6), (7.5, 1.6), color=INK, lw=3)
    box(ax, 7.6, 1.15, 2.1, 0.9, "6.0", color=GREEN, mono=True, size=18)
    label(ax, 1.35, 0.75, "argument", color=GREY)
    label(ax, 8.65, 0.75, "return value", color=GREY)
    return fig


@figure("adv_05_anatomy")
def anatomy():
    fig, ax = canvas(10, 3.95)
    size, x0 = 18, 0.7
    unit = mono_width("x", size)
    y1, y2, y3 = 2.75, 2.1, 1.45
    parts = (("def", BLUE), (" ", INK), ("greet_user", GREEN), ("(", INK), ("name", AMBER), (", ", INK),
             ("greeting", AMBER), ("=", INK), ('"Hello"', PURPLE), ("):", INK))
    at, col = {}, 0
    for text, color in parts:
        label(ax, x0 + col * unit, y1, text, mono=True, size=size, ha="left", color=color, bold=color != INK)
        at[text] = x0 + (col + len(text) / 2) * unit
        col += len(text)
    label(ax, x0 + 4 * unit, y2, '"""Return a greeting."""', mono=True, size=size, ha="left", color=GREY)
    label(ax, x0 + 4 * unit, y3, "return", mono=True, size=size, ha="left", color=RED, bold=True)
    label(ax, x0 + 11 * unit, y3, 'f"{greeting}, {name}!"', mono=True, size=size, ha="left")
    for word, text, color in (("def", "keyword", BLUE), ("greet_user", "name", GREEN),
                              ("name", "parameter", AMBER), ("greeting", "parameter", AMBER),
                              ('"Hello"', "default value", PURPLE)):
        label(ax, at[word], 3.7, text, color=color, bold=True, size=14)
        arrow(ax, (at[word], 3.52), (at[word], 3.0), color=color, lw=1.8, head=12)
    label(ax, 6.3, y2, "docstring: explains the function", color=GREY, bold=True, size=14, ha="left")
    ax.plot([x0 + 3.2 * unit] * 2, [y3 - 0.25, y2 + 0.22], color=INK, lw=2)
    label(ax, x0 + 3.2 * unit, 0.93, "body: 4 spaces", size=14, bold=True)
    arrow(ax, (x0 + 14 * unit, 0.95), (x0 + 9 * unit, y3 - 0.2), color=RED, lw=1.8, head=12)
    label(ax, x0 + 14.4 * unit, 0.93, "gives the result back", color=RED, size=14, bold=True, ha="left")
    return fig


@figure("adv_05_return_print")
def return_or_print():
    fig, ax = canvas(10, 3.6)
    rows = ((2.0, "a = double_print(21)", "print", RED, "the screen shows 42", "a is None"),
            (0.45, "b = double_return(21)", "return", GREEN, "", "b is 42"))
    for y, call, word, color, screen, result in rows:
        box(ax, 0.2, y, 3.5, 1.0, call, color=GREY, mono=True, size=16)
        if word == "print":
            arrow(ax, (3.8, y + 0.5), (4.95, y + 0.85), color=color, lw=3)
            box(ax, 5.05, y + 0.6, 2.35, 0.72, screen, color=GREY, size=14, dashed=True)
            arrow(ax, (3.8, y + 0.5), (7.6, y + 0.18), color=GREY, dashed=True, lw=1.8)
        else:
            arrow(ax, (3.8, y + 0.5), (7.6, y + 0.5), color=color, lw=3)
        label(ax, 4.2 if word == "print" else 5.7, y + (1.05 if word == "print" else 0.78), word, color=color,
              bold=True, mono=True, size=17)
        box(ax, 7.7, y, 2.05, 1.0, result, color=color, mono=True, size=17, bold=True)
    label(ax, 8.72, 0.18, "b + 1 works", color=GREEN, size=14, bold=True)
    label(ax, 8.72, 1.75, "a + 1 is an error", color=RED, size=14, bold=True)
    return fig


@figure("adv_05_call")
def matching_arguments():
    fig, ax = canvas(10, 3.4)
    label(ax, 0.2, 2.75, "definition", color=GREY, size=15, ha="left")
    label(ax, 0.2, 0.85, "call", color=GREY, size=15, ha="left")
    label(ax, 1.6, 2.75, "clean_mean(", mono=True, size=17, ha="left")
    label(ax, 1.6, 0.85, "clean_mean(", mono=True, size=17, ha="left")
    for x, w, text, color in ((3.35, 1.8, "readings", BLUE), (5.35, 1.8, "low=-50", GREY), (7.35, 1.8, "high=60", AMBER)):
        box(ax, x, 2.4, w, 0.7, text, color=color, mono=True, size=17)
    label(ax, 9.3, 2.75, ")", mono=True, size=17)
    box(ax, 3.35, 0.5, 1.8, 0.7, "sensor_a", color=BLUE, mono=True, size=17, bold=True)
    box(ax, 7.35, 0.5, 1.8, 0.7, "high=45", color=AMBER, mono=True, size=17, bold=True)
    label(ax, 9.3, 0.85, ")", mono=True, size=17)
    arrow(ax, (4.25, 1.25), (4.25, 2.32), color=BLUE, lw=3)
    arrow(ax, (8.25, 1.25), (8.25, 2.32), color=AMBER, lw=3)
    label(ax, 4.1, 1.78, "by position", color=BLUE, bold=True, size=14, ha="right")
    label(ax, 8.4, 1.78, "by name", color=AMBER, bold=True, size=14, ha="left")
    label(ax, 6.25, 1.85, "not given:\ndefault -50", color=GREY, bold=True, size=14)
    return fig


@figure("adv_05_scope")
def scope():
    fig, ax = canvas(10, 3.9)
    box(ax, 0.2, 0.2, 9.6, 3.5, "", color=BLUE, fill=WHITE, lw=2.5)
    label(ax, 0.5, 3.35, "notebook", color=BLUE, bold=True, size=17, ha="left")
    box(ax, 0.7, 1.35, 1.9, 0.9, "x = 10", color=BLUE, mono=True, size=20, bold=True)
    label(ax, 1.65, 0.95, "global: stays 10", color=BLUE, size=15)
    box(ax, 4.0, 0.55, 5.4, 2.7, "", color=AMBER, lw=2.5)
    label(ax, 4.3, 2.9, "inside show_x()", color=AMBER, bold=True, size=17, ha="left")
    box(ax, 4.5, 1.45, 1.9, 0.9, "x = 99", color=AMBER, fill=WHITE, mono=True, size=20, bold=True)
    label(ax, 6.65, 2.05, "local: another x,", size=15, ha="left")
    label(ax, 6.65, 1.72, "gone after the call", size=15, ha="left")
    label(ax, 6.7, 0.92, "in: parameters        out: return", color=GREY, bold=True, size=15)
    return fig


@figure("adv_05_star")
def star_arguments():
    fig, ax = canvas(10, 3.9)
    label(ax, 1.9, 3.6, "call", color=INK, bold=True)
    label(ax, 7.4, 3.6, "inside the function", color=INK, bold=True)
    box(ax, 0.2, 2.2, 3.4, 0.9, "total(1, 2, 3)", color=BLUE, mono=True, size=17)
    arrow(ax, (3.7, 2.65), (5.0, 2.65), color=BLUE, lw=3)
    label(ax, 4.35, 2.95, "*args", mono=True, bold=True, color=BLUE, size=17)
    box(ax, 5.1, 2.2, 4.7, 0.9, "args = (1, 2, 3)", color=BLUE, mono=True, size=17, bold=True)
    label(ax, 7.45, 1.95, "a tuple", color=GREY, size=15)
    box(ax, 0.2, 0.55, 3.4, 1.0, 'describe(\n  name="Alice", age=20)', color=AMBER, mono=True, size=14)
    arrow(ax, (3.7, 1.05), (5.0, 1.05), color=AMBER, lw=3)
    label(ax, 4.35, 1.35, "**kwargs", mono=True, bold=True, color=AMBER, size=17)
    box(ax, 5.1, 0.55, 4.7, 1.0, 'kwargs =\n{"name": "Alice", "age": 20}', color=AMBER, mono=True, size=15, bold=True)
    label(ax, 7.45, 0.3, "a dictionary", color=GREY, size=15)
    return fig


@figure("adv_05_default")
def mutable_default():
    fig, ax = canvas(10, 4.0)
    calls = ("add(1)", "add(2)", "add(3)")
    label(ax, 2.35, 3.7, "def add(item, bag=[])", mono=True, bold=True, color=RED, size=15)
    label(ax, 7.6, 3.7, "def add(item, bag=None)", mono=True, bold=True, color=GREEN, size=15)
    for i, call in enumerate(calls):
        y = 2.65 - i * 0.85
        box(ax, 0.2, y, 1.4, 0.62, call, color=GREY, mono=True, size=15)
        arrow(ax, (1.67, y + 0.31), (2.65, 1.98 + (1 - i) * 0.28), color=RED)
        box(ax, 5.4, y, 1.4, 0.62, call, color=GREY, mono=True, size=15)
        arrow(ax, (6.87, y + 0.31), (7.75, y + 0.31), color=GREEN)
        box(ax, 7.85, y, 1.4, 0.62, f"[{i + 1}]", color=GREEN, mono=True, size=17)
    ax.plot([5.0, 5.0], [0.2, 3.85], color="#d6dae0", lw=1.5)
    box(ax, 2.75, 1.5, 1.95, 0.95, "[1, 2, 3]", color=RED, mono=True, size=17, bold=True)
    label(ax, 2.45, 0.4, "one list, shared by all calls", color=RED, bold=True, size=14)
    label(ax, 7.4, 0.4, "a new list for each call", color=GREEN, bold=True, size=14)
    return fig


@figure("adv_05_lambda")
def sort_key():
    fig, ax = canvas(10, 4.2)
    people = (("Alice", 75000), ("Bob", 65000), ("Charlie", 80000), ("Diana", 90000))
    tone = {"Alice": BLUE, "Bob": GREEN, "Charlie": AMBER, "Diana": PURPLE}
    label(ax, 1.35, 3.95, "rows", bold=True)
    label(ax, 5.0, 3.95, "the value to sort by", bold=True)
    label(ax, 8.65, 3.95, "sorted", bold=True)
    for i, (name, salary) in enumerate(people):
        y = 3.05 - i * 0.7
        box(ax, 0.3, y, 2.1, 0.58, f"{name}, …", color=tone[name], size=15)
        arrow(ax, (2.48, y + 0.29), (4.25, y + 0.29), color=RED, lw=1.8)
        label(ax, 3.35, y + 0.46, "lambda", color=RED, mono=True, bold=True, size=13)
        box(ax, 4.35, y, 1.3, 0.58, salary, color=tone[name], mono=True, size=15)
    for i, (name, salary) in enumerate(sorted(people, key=lambda p: p[1], reverse=True)):
        box(ax, 7.6, 3.05 - i * 0.7, 2.1, 0.58, f"{name}, …", color=tone[name], size=15)
    arrow(ax, (5.85, 2.29), (7.45, 2.29), color=INK, lw=3)
    label(ax, 6.65, 2.6, "sorted()", mono=True, size=14, bold=True)
    box(ax, 1.55, 0.12, 6.9, 0.58, 'sorted(rows, key=lambda e: e["salary"], reverse=True)', color=GREY,
        fill=WHITE, mono=True, size=14.5)
    return fig
