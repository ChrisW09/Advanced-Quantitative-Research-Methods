"""Diagrams for introduction notebook 6, A First Look at Seaborn."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, arrow, box, canvas, figure,
                     label, table)


@figure("intro_06_call")
def one_call():
    fig, ax = canvas(10, 3.3)
    table(ax, 0.3, 2.6, ["continent", "internet", "startups"],
          [["Europe", "93", "8.2"], ["Asia", "52", "1.2"], ["Africa", "40", "0.9"]],
          col_w=1.25, row_h=0.5, size=14, color=INK)
    label(ax, 2.2, 2.95, "df", mono=True, size=17, bold=True)
    arrow(ax, (4.25, 1.6), (4.95, 1.6), lw=3, head=22)
    box(ax, 5.05, 0.55, 4.65, 2.1, color=BLUE)
    for i, (text, note, color) in enumerate((("data=df", "which table?", INK), ('x="internet"', "left to right", AMBER),
                                             ('y="startups"', "bottom to top", GREEN),
                                             ('hue="continent"', "colour", PURPLE))):
        y = 2.3 - i * 0.47
        label(ax, 5.3, y, text, mono=True, size=16, ha="left", color=color, bold=True)
        label(ax, 9.5, y, note, size=14, ha="right", color=GREY)
    label(ax, 7.35, 2.95, "sns.scatterplot(...)", mono=True, size=17, color=BLUE, bold=True)
    label(ax, 5, 0.2, "You name the columns. Seaborn draws, colours and labels.", size=15, color=GREY)
    return fig
