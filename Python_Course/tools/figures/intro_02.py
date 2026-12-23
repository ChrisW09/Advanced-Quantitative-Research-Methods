"""Diagrams for introduction notebook 2, Data Structures."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, WHITE, arrow, box, canvas,
                     cells, figure, label, table)


@figure("intro_02_three")
def three_containers():
    fig, ax = canvas(10, 3.7)
    for x, title, color, code, line in (
            (0.2, "List", BLUE, "[4, 5, 3]", "many similar things"),
            (3.45, "Tuple", AMBER, "(52.52, 13.40)", "one fixed record"),
            (6.7, "Dictionary", GREEN, '{"age": 31}', "one thing, named fields")):
        box(ax, x, 0.35, 3.1, 3.0, color=color)
        label(ax, x + 1.55, 2.85, title, color=color, bold=True, size=21)
        box(ax, x + 0.2, 1.6, 2.7, 0.75, code, color=color, fill=WHITE, mono=True, size=17)
        label(ax, x + 1.55, 0.95, line, size=15)
    return fig


@figure("intro_02_index")
def list_index():
    fig, ax = canvas(10, 2.9)
    label(ax, 0.2, 1.55, "scores", mono=True, size=18, ha="left", bold=True)
    cells(ax, 2.1, 1.1, ["4", "5", "3", "5", "4"], w=1.45, h=0.9, size=22, highlight=(0, 4))
    for i in range(5):
        x = 2.1 + (i + 0.48) * 1.45
        color = AMBER if i in (0, 4) else GREY
        label(ax, x, 2.35, str(i), mono=True, size=18, color=color, bold=i in (0, 4))
        label(ax, x, 0.72, str(i - 5), mono=True, size=18, color=color, bold=i in (0, 4))
    label(ax, 0.2, 2.35, "from the front", size=14, ha="left", color=GREY)
    label(ax, 0.2, 0.72, "from the end", size=14, ha="left", color=GREY)
    label(ax, 5.6, 0.22, "Counting starts at 0. The last item is always [-1].", size=15, color=GREY)
    return fig


@figure("intro_02_unpack")
def unpack():
    fig, ax = canvas(10, 2.7)
    label(ax, 0.5, 2.0, "location =", mono=True, size=18, ha="left")
    box(ax, 2.6, 1.6, 2.2, 0.8, "52.52", color=BLUE, mono=True, size=20)
    box(ax, 5.0, 1.6, 2.2, 0.8, "13.40", color=AMBER, mono=True, size=20)
    arrow(ax, (3.7, 1.55), (3.7, 0.95), color=BLUE)
    arrow(ax, (6.1, 1.55), (6.1, 0.95), color=AMBER)
    box(ax, 3.1, 0.3, 1.2, 0.6, "lat", color=BLUE, fill=BLUE, mono=True, size=17, text_color=WHITE, bold=True)
    box(ax, 5.5, 0.3, 1.2, 0.6, "lon", color=AMBER, fill=AMBER, mono=True, size=17, text_color=WHITE, bold=True)
    label(ax, 7.6, 1.25, "matched\nby position", size=15, color=GREY, ha="left")
    return fig


@figure("intro_02_dict")
def dictionary():
    fig, ax = canvas(10, 3.3)
    label(ax, 2.05, 2.95, "key", color=GREEN, bold=True, size=18)
    label(ax, 6.0, 2.95, "value", color=BLUE, bold=True, size=18)
    for i, (key, value) in enumerate((('"name"', '"Amina"'), ('"age"', "31"), ('"field"', '"Sociology"'))):
        y = 1.95 - i * 0.85
        box(ax, 0.9, y, 2.3, 0.68, key, color=GREEN, mono=True, size=18)
        arrow(ax, (3.3, y + 0.34), (4.4, y + 0.34), color=GREY)
        box(ax, 4.5, y, 3.0, 0.68, value, color=BLUE, mono=True, size=18)
    label(ax, 7.8, 1.7, "look up by name:", size=15, ha="left")
    label(ax, 7.8, 1.25, 'person["age"]', size=15, ha="left", mono=True, bold=True)
    return fig


@figure("intro_02_table")
def list_of_dicts():
    fig, ax = canvas(10, 3.2)
    rows = (('{"name": "Amina", "age": 32}', BLUE), ('{"name": "Ben",   "age": 27}', AMBER),
            ('{"name": "Chen",  "age": 41}', GREEN))
    label(ax, 2.75, 2.85, "list of dictionaries", bold=True, size=17)
    for i, (text, color) in enumerate(rows):
        box(ax, 0.3, 1.75 - i * 0.75, 4.9, 0.65, text, color=color, mono=True, size=15)
    arrow(ax, (5.45, 1.35), (6.35, 1.35), lw=3, head=22)
    label(ax, 8.05, 2.85, "table", bold=True, size=17)
    table(ax, 6.6, 2.55, ["name", "age"], [["Amina", "32"], ["Ben", "27"], ["Chen", "41"]],
          col_w=1.45, row_h=0.56, color=INK, size=16, row_colors=[BLUE, AMBER, GREEN])
    return fig
