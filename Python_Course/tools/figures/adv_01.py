"""Diagrams for advanced notebook 1, Python Basics for Data Science."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, TINT, WHITE, arrow,
                     box, canvas, cells, figure, label)


@figure("adv_01_recap")
def recap():
    fig, ax = canvas(10, 3.1)
    items = (("42", "count", "int", BLUE), ("19.99", "price", "float", AMBER),
             ('"Berlin"', "city", "str", GREEN), ("True", "is_open", "bool", PURPLE),
             ("None", "answer", "NoneType", GREY))
    for i, (value, name, kind, color) in enumerate(items):
        x = 0.2 + i * 1.94
        label(ax, x + 0.88, 2.82, kind, color=color if color != GREY else INK, bold=True,
              mono=True, size=17)
        box(ax, x, 1.5, 1.76, 1.0, value, color=color, mono=True, size=18)
        ax.plot([x + 0.88] * 2, [1.5, 1.12], color=color, lw=2.2)
        box(ax, x + 0.18, 0.6, 1.4, 0.54, name, color=color, fill=color, mono=True, size=15,
            text_color=WHITE, bold=True)
    label(ax, 0.2 + 4 * 1.94 + 0.88, 0.25, "no value yet", size=15, color=GREY)
    return fig


@figure("adv_01_convert")
def convert():
    fig, ax = canvas(10, 4.7)
    for x, text, color in ((1.3, "str", GREEN), (5.0, "float", AMBER), (8.7, "int", BLUE)):
        label(ax, x, 4.42, text, color=color, bold=True, mono=True, size=18)

    def step(x0, x1, y, text, color=INK, dashed=False):
        arrow(ax, (x0, y), (x1, y), color=color, dashed=dashed)
        label(ax, (x0 + x1) / 2, y + 0.24, text, mono=True, size=15, color=color, bold=True)

    box(ax, 0.3, 3.3, 2.0, 0.8, '"25"', color=GREEN, mono=True, size=19)
    step(2.45, 7.55, 3.7, "int()")
    box(ax, 7.7, 3.3, 2.0, 0.8, "25", color=BLUE, mono=True, size=19)

    box(ax, 0.3, 2.25, 2.0, 0.8, '"3.9"', color=GREEN, mono=True, size=19)
    step(2.45, 3.85, 2.65, "float()")
    box(ax, 4.0, 2.25, 2.0, 0.8, "3.9", color=AMBER, mono=True, size=19)
    step(6.15, 7.55, 2.65, "int()")
    box(ax, 7.7, 2.25, 2.0, 0.8, "3", color=BLUE, mono=True, size=19)

    box(ax, 0.3, 1.2, 2.0, 0.8, '"3.9"', color=GREEN, mono=True, size=19)
    step(2.45, 7.55, 1.6, "int()", color=RED, dashed=True)
    box(ax, 7.7, 1.2, 2.0, 0.8, "ValueError", color=RED, mono=True, size=16, bold=True)

    box(ax, 0.3, 0.15, 2.0, 0.8, '"False"', color=GREEN, mono=True, size=19)
    step(2.45, 3.85, 0.55, "bool()")
    box(ax, 4.0, 0.15, 2.0, 0.8, "True", color=PURPLE, mono=True, size=19)
    label(ax, 6.2, 0.55, "every text that is not empty", size=15, color=PURPLE, ha="left")
    return fig


@figure("adv_01_rounding")
def rounding():
    fig, ax = canvas(10, 4.6)
    zero, unit = 6.4, 0.98
    rows = (("int(x)", "towards zero", BLUE, -2, 2), ("x // 1", "always down", AMBER, -3, 2),
            ("round(x)", "to the nearest", GREEN, -3, 3))
    label(ax, zero - 2.7 * unit, 4.4, "x = -2.7", mono=True, size=15, bold=True)
    label(ax, zero + 2.7 * unit, 4.4, "x = 2.7", mono=True, size=15, bold=True)
    for r, (code, meaning, color, left, right) in enumerate(rows):
        y = 3.6 - r * 1.38
        label(ax, 0.3, y + 0.18, code, mono=True, bold=True, color=color, size=19, ha="left")
        label(ax, 0.3, y - 0.24, meaning, size=15, ha="left")
        ax.plot([zero - 3.3 * unit, zero + 3.3 * unit], [y, y], color=GREY, lw=2, zorder=1)
        for n in range(-3, 4):
            x = zero + n * unit
            hit = n in (left, right)
            ax.plot([x, x], [y - 0.09, y + 0.09], color=GREY, lw=2, zorder=1)
            if hit:
                box(ax, x - 0.24, y - 0.62, 0.48, 0.44, n, color=color, fill=color,
                    text_color=WHITE, mono=True, size=15, bold=True)
            else:
                label(ax, x, y - 0.4, n, mono=True, size=14, color=GREY)
        for value, target in ((-2.7, left), (2.7, right)):
            x0, x1 = zero + value * unit, zero + target * unit
            ax.plot([x0], [y], "o", color=INK, ms=10, zorder=6)
            bend = 0.55 if abs(x1 - x0) > 0.5 else 1.1
            arrow(ax, (x0, y + 0.1), (x1, y + 0.1), color=color, lw=2.6, head=15,
                  curve=bend if x1 < x0 else -bend)
    return fig


@figure("adv_01_halves")
def halves():
    fig, ax = canvas(10, 2.3)
    x0, unit = 0.9, 1.36
    ax.plot([x0 - 0.4, x0 + 6 * unit + 0.4], [0.95, 0.95], color=GREY, lw=2, zorder=1)
    for n in range(7):
        even = n % 2 == 0
        if even:
            box(ax, x0 + n * unit - 0.27, 0.15, 0.54, 0.5, n, color=GREEN, fill=GREEN,
                text_color=WHITE, bold=True, mono=True, size=17)
        else:
            label(ax, x0 + n * unit, 0.4, n, mono=True, color=GREY, size=16)
        ax.plot([x0 + n * unit] * 2, [0.86, 1.04], color=GREY, lw=2, zorder=1)
    for k in range(6):
        value = k + 0.5
        x = x0 + value * unit
        target = x0 + round(value) * unit
        label(ax, x, 2.02, value, mono=True, size=16, bold=True)
        arrow(ax, (x, 1.8), (target + (0.07 if target < x else -0.07), 1.08), color=GREEN)
    return fig


@figure("adv_01_divmod")
def divmod_groups():
    fig, ax = canvas(10, 2.7)
    for g in range(4):
        x = 1.05 + g * 2.0
        full = g < 3
        color = BLUE if full else AMBER
        n = 5 if full else 2
        box(ax, x, 1.1, 1.8, 1.0, color=color, dashed=not full)
        for k in range(n):
            ax.plot([x + 0.26 + k * 0.32], [1.6], "o", ms=14, color=color, zorder=5)
    label(ax, 5, 2.42, "17 dots in groups of 5", size=16, color=INK)
    label(ax, 3.95, 0.72, "17 // 5 = 3", mono=True, size=19, color=BLUE, bold=True)
    label(ax, 3.95, 0.28, "full groups", size=15, color=GREY)
    label(ax, 7.95, 0.72, "17 % 5 = 2", mono=True, size=19, color=AMBER, bold=True)
    label(ax, 7.95, 0.28, "left over", size=15, color=GREY)
    return fig


def _node(ax, x, y, text, color, r=0.36):
    ax.plot([x], [y], "o", ms=r * 144, markerfacecolor=TINT[color], markeredgecolor=color,
            markeredgewidth=2, zorder=3)
    label(ax, x, y - (0.06 if text == "*" else 0), text, mono=True, size=21, bold=True)


@figure("adv_01_precedence")
def precedence():
    fig, ax = canvas(10, 4.1)
    for x, code, result, top, sub, sub_left in (
            (2.5, "2 + 3 * 4", "14", "+", ("*", "3", "4", "12"), False),
            (7.5, "(2 + 3) * 4", "20", "*", ("+", "2", "3", "5"), True)):
        label(ax, x, 3.8, code, mono=True, size=21, bold=True)
        side = -1 if sub_left else 1
        sx, lx = x + side * 0.95, x - side * 0.95
        for a, b in (((x, 2.8), (sx, 1.75)), ((x, 2.8), (lx, 1.75)),
                     ((sx, 1.75), (sx - 0.7, 0.6)), ((sx, 1.75), (sx + 0.7, 0.6))):
            ax.plot([a[0], b[0]], [a[1], b[1]], color=GREY, lw=2, zorder=1)
        _node(ax, x, 2.8, top, BLUE)
        _node(ax, sx, 1.75, sub[0], AMBER)
        _node(ax, lx, 1.75, "4" if sub_left else "2", GREY)
        _node(ax, sx - 0.7, 0.6, sub[1], GREY)
        _node(ax, sx + 0.7, 0.6, sub[2], GREY)
        label(ax, sx + side * 0.55, 1.95, f"first: {sub[3]}", size=16, color=AMBER, bold=True,
              ha="left" if side > 0 else "right")
        label(ax, x + 0.55, 3.0, f"then: {result}", size=16, color=BLUE, bold=True, ha="left")
    ax.plot([5, 5], [0.3, 3.9], color="#d6dae0", lw=1.5)
    return fig


@figure("adv_01_float")
def float_grid():
    fig, ax = canvas(10, 3.0)
    y, left, step = 1.45, 1.1, 2.6
    ax.plot([0.3, 9.7], [y, y], color=GREY, lw=2, zorder=1)
    for k in range(4):
        x = left + k * step
        color = {1: GREEN, 2: RED}.get(k, GREY)
        ax.plot([x], [y], "o", ms=15, color=color, zorder=4)
    # The true 0.3 lies one fifth of a step to the right of the stored 0.3.
    x = left + step * 1.2
    ax.plot([x, x], [y - 0.2, y + 0.2], color=INK, lw=2.5, zorder=5)
    arrow(ax, (5.0, 2.45), (x + 0.03, y + 0.24), color=INK)
    label(ax, 5.0, 2.68, "the exact 0.3 has no dot of its own", size=16)
    label(ax, left + step, 0.95, "0.3", mono=True, bold=True, size=19, color=GREEN)
    label(ax, left + step, 0.55, "is stored here", size=15, color=GREEN)
    label(ax, left + 2 * step, 0.95, "0.1 + 0.2", mono=True, bold=True, size=19, color=RED)
    label(ax, left + 2 * step, 0.55, "lands here", size=15, color=RED)
    label(ax, 5, 0.17, "Dots: the numbers that a float can store. Their distance here is about 0.00000000000000006.",
          size=14, color=GREY)
    return fig


@figure("adv_01_string")
def string_index():
    fig, ax = canvas(10, 2.6)
    text = "Data Science"
    cells(ax, 0.3, 1.0, list(text), w=0.785, h=0.85, size=21, highlight=(0, 1, 2, 3),
          above=[str(i) for i in range(12)], below=[str(i) for i in range(-12, 0)])
    label(ax, 1.86, 2.4, "text[:4]", mono=True, bold=True, color=AMBER, size=17)
    arrow(ax, (8.0, 0.33), (9.05, 0.6), color=BLUE)
    label(ax, 7.9, 0.3, "text[-1]", mono=True, bold=True, color=BLUE, size=17, ha="right")
    label(ax, 3.82, 1.42, "space", size=14, color=GREY)
    return fig


@figure("adv_01_fstring")
def fstring_spec():
    fig, ax = canvas(10, 4.0)
    parts = (('f"{', None, None), ("revenue", BLUE, "value"), (":", None, None),
             (">", PURPLE, "right"), ("14", GREEN, "width"), (",", RED, "thousands"),
             (".2f", AMBER, "decimals"), ('}"', None, None))
    widths = (0.95, 2.1, 0.4, 1.05, 1.05, 1.35, 1.35, 0.6)
    x = 0.55
    for (text, color, note), w in zip(parts, widths):
        if color is None:
            label(ax, x + w / 2, 2.95, text, mono=True, size=25)
        else:
            box(ax, x + 0.04, 2.55, w - 0.08, 0.8, text, color=color, mono=True, size=24, bold=True)
            label(ax, x + w / 2, 2.27, note, size=15, color=color, bold=True)
        x += w
    label(ax, 6.4, 3.7, "how to show it", size=16, color=GREY)
    label(ax, 2.55, 3.7, "what to show", size=16, color=GREY)
    shown = f"{1234567.891:>14,.2f}"
    left, w = 0.98, 0.575
    for i, char in enumerate(shown):
        color = RED if char == "," else AMBER if i > 10 else GREY if char == " " else BLUE
        box(ax, left + i * w, 0.75, w * 0.94, 0.7, char.strip(), color=color, mono=True, size=20)
    ax.annotate("", (left, 0.5), (left + 14 * w, 0.5),
                arrowprops=dict(arrowstyle="<->", color=GREEN, lw=2))
    label(ax, 5, 0.22, "14 characters", size=15, color=GREEN, bold=True)
    return fig
