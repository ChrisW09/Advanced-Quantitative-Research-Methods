"""Diagrams for advanced notebook 8, data cleaning and preprocessing."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow, box,
                     canvas, figure, label, plt, table)

LINE = "#d6dae0"


def grid(ax, x, y, header, rows, col_w, row_h=0.46, size=14, marks=None, color=BLUE, mono_cols=()):
    """A table whose TOP left corner is (x, y). marks: {(row, column): colour}."""
    marks = marks or {}
    left = [x + sum(col_w[:j]) for j in range(len(col_w))]
    for j, name in enumerate(header):
        ax.add_patch(plt.Rectangle((left[j], y - row_h), col_w[j], row_h, facecolor=color,
                                   edgecolor=WHITE, lw=1.5, zorder=2))
        label(ax, left[j] + col_w[j] / 2, y - row_h / 2, name, size=size, color=WHITE, bold=True)
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            mark = marks.get((i, j))
            bottom = y - row_h * (i + 2)
            ax.add_patch(plt.Rectangle((left[j], bottom), col_w[j], row_h, lw=2 if mark else 1,
                                       facecolor=TINT[mark] if mark else WHITE,
                                       edgecolor=mark or LINE, zorder=3 if mark else 2))
            label(ax, left[j] + col_w[j] / 2, bottom + row_h / 2, value, size=size,
                  bold=bool(mark), color=INK, mono=j in mono_cols)
    return left


@figure("adv_08_messy")
def messy():
    fig, ax = canvas(10, 4.95)
    header = ("id", "city", "age", "income", "hours")
    rows = (("1001", '"Hamburg"', "61", "3000", '"1.0"'), ("1003", '"berlin"', "63", "3230", '"2.8"'),
            ("1004", '"Munich"', "33", "NaN", '"n/a"'), ("1006", '" Berlin "', "53", "2520", '"6.0"'),
            ("1016", '"Berlin"', "52", "2890", '"2.1"'), ("1016", '"Berlin"', "52", "2890", '"2.1"'),
            ("1019", '"Hamburg"', "217", "3080", '"1.3"'), ("1022", '"Muenchen"', "41", "3260", '"3.0"'),
            ("1026", '"Berlin"', "25", "2300", '"2,5"'))
    marks = {(1, 1): PURPLE, (3, 1): PURPLE, (7, 1): PURPLE, (2, 3): AMBER, (2, 4): AMBER,
             (6, 2): RED, (8, 4): BLUE}
    marks.update({(5, j): GREEN for j in range(5)})
    top = 4.8
    grid(ax, 0.25, top, header, rows, (0.9, 1.75, 0.8, 1.15, 1.0), marks=marks, color=INK, size=15)
    notes = ((1, PURPLE, "one city, many spellings"), (2, AMBER, "missing (once hidden as text)"),
             (5, GREEN, "the same row twice"), (6, RED, "impossible value"),
             (8, BLUE, "a number written as text"))
    for row, color, text in notes:
        y = top - 0.46 * (row + 1.5)
        ax.plot([5.95, 6.25], [y, y], color=color, lw=2.2)
        label(ax, 6.35, y, text, size=16, color=color, bold=True, ha="left")
    return fig


@figure("adv_08_spelling")
def spelling():
    fig, ax = canvas(10, 3.75)
    steps = (("raw", GREY, ('" Berlin "', '"BERLIN"', '"berlin"', '"Muenchen"', '"munich"')),
             (".str.strip()", BLUE, ('"Berlin"', '"BERLIN"', '"berlin"', '"Muenchen"', '"munich"')),
             (".str.title()", GREEN, ('"Berlin"', '"Berlin"', '"Berlin"', '"Muenchen"', '"Munich"')),
             (".replace({…})", AMBER, ('"Berlin"', '"Berlin"', '"Berlin"', '"Munich"', '"Munich"')))
    changed = {1: (0,), 2: (1, 2, 4), 3: (3,)}
    for k, (name, color, values) in enumerate(steps):
        x = 0.2 + k * 2.5
        label(ax, x + 1.02, 3.45, name, size=17, mono=k > 0, bold=True, color=color)
        for i, value in enumerate(values):
            on = i in changed.get(k, ())
            box(ax, x, 2.55 - i * 0.57, 2.05, 0.5, value, color=color if on else LINE,
                fill=None if on else WHITE, mono=True, size=15, bold=on)
        if k < 3:
            arrow(ax, (x + 2.1, 1.66), (x + 2.46, 1.66), color=GREY, head=14)
    return fig


@figure("adv_08_strategies")
def strategies():
    fig, ax = canvas(10, 3.9)
    rows = (("33", "NaN"), ("61", "3000"), ("38", "3460"), ("20", "NaN"), ("53", "2520"))
    known = [r for r in rows if r[1] != "NaN"]
    ages = [r[0] for r in rows]
    top, h = 3.3, 0.46
    label(ax, 1.0, 3.6, "two gaps", size=16, bold=True, color=INK)
    grid(ax, 0.1, top, ("age", "income"), rows, (0.7, 1.05), color=INK, marks={(0, 1): AMBER, (3, 1): AMBER})
    label(ax, 3.35, 3.6, "drop", size=16, bold=True, color=RED)
    grid(ax, 2.5, top, ("age", "income"), known, (0.7, 1.05), color=RED)
    label(ax, 3.37, 1.05, "Two people are gone.", size=14, color=RED)
    label(ax, 5.75, 3.6, "fill", size=16, bold=True, color=BLUE)
    filled = [v if v != "NaN" else "3000" for _, v in rows]
    grid(ax, 4.9, top, ("age", "income"), list(zip(ages, filled)), (0.7, 1.05), color=BLUE,
         marks={(0, 1): BLUE, (3, 1): BLUE})
    label(ax, 5.77, 0.25, "Two values are invented.", size=14, color=BLUE)
    label(ax, 8.6, 3.6, "fill and flag", size=16, bold=True, color=GREEN)
    flags = ["True" if v == "NaN" else "False" for _, v in rows]
    grid(ax, 7.3, top, ("age", "income", "missing"), list(zip(ages, filled, flags)), (0.65, 0.95, 1.0),
         color=GREEN, marks={(0, 1): GREEN, (3, 1): GREEN, (0, 2): GREEN, (3, 2): GREEN})
    label(ax, 8.6, 0.25, "The gap stays visible.", size=14, color=GREEN)
    return fig


@figure("adv_08_onehot")
def onehot():
    fig, ax = canvas(10, 3.0)
    cities = ("Hamburg", "Berlin", "Munich", "Berlin")
    names = ("city_Berlin", "city_Hamburg", "city_Munich")
    h = 0.5
    grid(ax, 0.4, 2.75, ("city",), [(c,) for c in cities], (1.6,), row_h=h, size=16, color=INK)
    arrow(ax, (2.25, 1.45), (3.75, 1.45), color=INK)
    label(ax, 3.0, 1.8, "get_dummies", size=15, mono=True, bold=True)
    rows = [[str(int(name == f"city_{c}")) for name in names] for c in cities]
    marks = {(i, j): GREEN for i, row in enumerate(rows) for j, v in enumerate(row) if v == "1"}
    grid(ax, 4.0, 2.75, names, rows, (1.85, 1.95, 1.85), row_h=h, size=16, marks=marks)
    return fig


@figure("adv_08_merge")
def merge():
    fig, ax = canvas(10, 4.45)
    tone = {"Hamburg": GREEN, "Berlin": BLUE, "Munich": PURPLE}
    cities = ("Hamburg", "Berlin", "Berlin", "Munich", "Leipzig")
    rent = {"Berlin": "13", "Hamburg": "12", "Munich": "19"}
    h, top = 0.48, 3.75
    y = [top - h * (i + 1.5) for i in range(5)]
    label(ax, 1.05, 4.1, "persons", size=16, bold=True, mono=True)
    grid(ax, 0.1, top, ("id", "city"), [(str(i + 1), c) for i, c in enumerate(cities)], (0.6, 1.3), row_h=h,
         size=15, color=INK, marks={(i, 1): tone[c] for i, c in enumerate(cities) if c in tone})
    label(ax, 4.4, 4.1, "rents", size=16, bold=True, mono=True)
    grid(ax, 3.3, top, ("city", "rent"), list(rent.items()), (1.3, 0.9), row_h=h, size=15, color=INK,
         marks={(i, 0): tone[c] for i, c in enumerate(rent)})
    for i, city in enumerate(cities):
        if city in rent:
            arrow(ax, (2.04, y[i]), (3.24, y[list(rent).index(city)]), color=tone[city], lw=1.8, head=13)
    label(ax, 2.1, y[4], "no partner", size=14, color=AMBER, bold=True, ha="left")
    arrow(ax, (5.75, y[1]), (6.65, y[1]), color=INK)
    label(ax, 8.25, 4.1, 'how="left"', size=16, bold=True, mono=True)
    rows = [(str(i + 1), c, rent.get(c, "NaN")) for i, c in enumerate(cities)]
    grid(ax, 6.85, top, ("id", "city", "rent"), rows, (0.6, 1.3, 0.9), row_h=h, size=15, color=INK,
         marks={(4, 2): AMBER, **{(i, 2): tone[c] for i, c in enumerate(cities) if c in tone}})
    label(ax, 1.05, 0.5, "The key is the city:\nboth tables have it.", size=14, color=GREY)
    label(ax, 8.25, 0.5, 'All 5 persons stay.\nhow="inner" would drop person 5.', size=14, color=AMBER)
    return fig
