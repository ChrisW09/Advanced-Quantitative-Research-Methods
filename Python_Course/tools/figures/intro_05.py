"""Diagrams for introduction notebook 5, First Steps with Pandas."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, RED, arrow, box,
                     canvas, figure, label, table)


@figure("intro_05_table")
def rows_and_columns():
    fig, ax = canvas(10, 3.3)
    table(ax, 2.6, 2.75, ["country", "continent", "internet %"],
          [["Germany", "Europe", "93"], ["India", "Asia", "52"], ["Kenya", "Africa", "40"]],
          col_w=[1.7, 1.7, 1.7], row_h=0.56, size=16, hi_rows=(1,))
    arrow(ax, (1.75, 1.35), (2.5, 1.35), color=AMBER)
    label(ax, 1.65, 1.35, "a row:\none country", size=15, color=AMBER, bold=True, ha="right")
    arrow(ax, (6.85, 3.05), (6.85, 2.8), color=BLUE)
    label(ax, 7.05, 3.08, "a column: one property", size=15, color=BLUE, bold=True, ha="left")
    label(ax, 5.15, 0.2, "DataFrame: a table that Python can calculate with", size=15, color=GREY)
    return fig


@figure("intro_05_filter")
def filter_rows():
    fig, ax = canvas(10, 3.4)
    data = [["Germany", "93"], ["India", "52"], ["Japan", "84"], ["Canada", "94"]]
    table(ax, 0.2, 2.9, ["country", "internet"], data, col_w=1.35, row_h=0.52, size=15)
    label(ax, 1.55, 3.15, "df", mono=True, size=16, bold=True)
    label(ax, 4.15, 3.15, "internet >= 90 ?", mono=True, size=15, bold=True)
    for i, ok in enumerate((True, False, False, True)):
        y = 2.9 - 0.52 * (i + 2)
        box(ax, 3.45, y + 0.04, 1.4, 0.44, str(ok), color=GREEN if ok else RED, mono=True, size=15, bold=ok)
    arrow(ax, (5.2, 1.55), (6.5, 1.55), lw=3, head=22)
    label(ax, 5.85, 1.95, "keep True", size=15, color=GREEN, bold=True)
    table(ax, 6.85, 2.4, ["country", "internet"], [data[0], data[3]], col_w=1.4, row_h=0.52, size=15,
          color=GREEN)
    return fig


@figure("intro_05_groupby")
def split_average_combine():
    fig, ax = canvas(10, 3.9)
    rows = [["Asia", "52"], ["Europe", "93"], ["Asia", "84"], ["Africa", "40"], ["Europe", "92"], ["Africa", "42"]]
    color = {"Asia": AMBER, "Europe": BLUE, "Africa": GREEN}
    label(ax, 1.4, 3.65, "example: 6 rows", size=15, bold=True)
    table(ax, 0.2, 3.4, ["continent", "internet"], rows, col_w=1.2, row_h=0.46, size=14, color=INK,
          row_colors=[color[r[0]] for r in rows])
    label(ax, 5.0, 3.65, "1. split", size=15, bold=True)
    for i, name in enumerate(("Africa", "Asia", "Europe")):
        y = 2.4 - i * 1.08
        values = [r[1] for r in rows if r[0] == name]
        arrow(ax, (2.75, 1.85), (3.95, y + 0.42), color=GREY, lw=1.6)
        box(ax, 4.05, y, 1.9, 0.85, f"{name}\n{values[0]}, {values[1]}", color=color[name], size=15)
        arrow(ax, (6.05, y + 0.42), (7.45, y + 0.42), color=GREY, lw=1.6)
        mean = sum(map(float, values)) / len(values)
        box(ax, 7.55, y, 2.1, 0.85, f"{name}\n{mean:.1f}", color=color[name], size=15, bold=True)
    label(ax, 6.75, 3.65, "2. average", size=15, bold=True)
    label(ax, 8.6, 3.65, "3. combine", size=15, bold=True)
    return fig
