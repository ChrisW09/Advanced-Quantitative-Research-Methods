"""Diagrams for advanced notebook 4, Dictionaries and Nested Data."""

from .common import (AMBER, BLUE, GREEN, GREY, INK, PURPLE, WHITE, arrow, box,
                     canvas, figure, label, table)


@figure("adv_04_lookup")
def lookup():
    fig, ax = canvas(10, 3.9)
    label(ax, 5.0, 3.6, "keys", color=BLUE, bold=True)
    label(ax, 7.9, 3.6, "values", color=GREEN, bold=True)
    rows = (('"name"', '"Alice"'), ('"age"', "20"), ('"major"', '"Computer Science"'), ('"gpa"', "3.8"))
    for i, (key, value) in enumerate(rows):
        y, hit = 2.68 - i * 0.72, key == '"major"'
        box(ax, 4.1, y, 1.8, 0.58, key, color=AMBER if hit else BLUE, mono=True, bold=hit, lw=3 if hit else 1.6)
        arrow(ax, (5.98, y + 0.29), (6.52, y + 0.29), color=AMBER if hit else GREY, lw=3 if hit else 1.6)
        box(ax, 6.6, y, 2.7, 0.58, value, color=AMBER if hit else GREEN, mono=True, bold=hit, lw=3 if hit else 1.6)
    box(ax, 0.3, 1.21, 2.75, 0.64, 'student["major"]', color=AMBER, mono=True, bold=True)
    arrow(ax, (3.15, 1.53), (4.0, 1.53), color=AMBER, lw=3)
    label(ax, 1.67, 2.15, "look up by key", color=AMBER, bold=True, size=15)
    return fig


@figure("adv_04_tree")
def tree():
    fig, ax = canvas(10, 4.8)
    x = (0.2, 2.75, 5.0, 7.3)
    wide = (1.95, 1.25, 1.4, 1.5)
    root, s1, s2 = 2.3, 3.1, 1.1
    level2 = {"name": 4.05, "major": 3.2, "grades": 2.0}
    level3 = {"Math": 2.5, "Science": 1.78, "English": 1.06}
    marks = {"Math": "85", "Science": "92", "English": "78"}

    def node(col, y, text, hit=False, color=BLUE):
        box(ax, x[col], y, wide[col], 0.55, text, color=AMBER if hit else color, mono=True,
            size=14, bold=hit, lw=3 if hit else 1.6)

    def link(col, y0, y1, hit=False):
        arrow(ax, (x[col] + wide[col] + 0.04, y0 + 0.275), (x[col + 1] - 0.05, y1 + 0.275),
              color=AMBER if hit else GREY, lw=3 if hit else 1.4, head=16 if hit else 11)

    node(0, root, "students_db", True)
    node(1, s1, '"S001"', True)
    node(1, s2, '"S002"')
    link(0, root, s1, True)
    link(0, root, s2)
    for name, y in level2.items():
        node(2, y, f'"{name}"', name == "grades")
        link(1, s1, y, name == "grades")
    label(ax, 4.12, s2 + 0.275, "…", color=GREY, size=20, ha="left")
    for name, y in level3.items():
        hit = name == "Math"
        node(3, y, f'"{name}"', hit)
        link(2, level2["grades"], y, hit)
        box(ax, 9.05, y, 0.7, 0.55, marks[name], color=AMBER if hit else GREEN, mono=True, size=14,
            bold=hit, lw=3 if hit else 1.6)
    for name, text in (("name", '"Alice Johnson"'), ("major", '"Computer Science"')):
        label(ax, 6.55, level2[name] + 0.275, text, mono=True, size=13, color=GREEN, ha="left")
    box(ax, 1.6, 0.12, 6.8, 0.6, 'students_db["S001"]["grades"]["Math"]   →   85', color=AMBER,
        fill=WHITE, mono=True, size=16, bold=True)
    return fig


@figure("adv_04_table")
def list_is_table():
    fig, ax = canvas(10, 3.7)
    label(ax, 2.75, 3.4, "list of dictionaries", color=INK, bold=True)
    label(ax, 8.0, 3.4, "table", color=INK, bold=True)
    people = (("Alice", 75000), ("Bob", 65000), ("Charlie", 80000))
    label(ax, 0.1, 2.24, "[", mono=True, size=20, ha="left")
    label(ax, 5.2, 0.98, "]", mono=True, size=20, ha="left")
    for i, (name, salary) in enumerate(people):
        hit = i == 1
        box(ax, 0.42, 1.99 - i * 0.62, 4.65, 0.52, f'{{"name": "{name}", "salary": {salary}}}',
            color=AMBER if hit else GREY, mono=True, size=13.5, bold=hit, lw=2.5 if hit else 1.3)
    arrow(ax, (5.2, 1.63), (6.3, 1.63), color=AMBER, lw=3)
    table(ax, 6.4, 3.18, ["name", "salary"], people, col_w=1.6, row_h=0.62, size=15, hi_rows=(1,))
    label(ax, 2.75, 2.85, "one dictionary = one row", size=15, color=AMBER, bold=True)
    label(ax, 8.0, 0.35, "keys = column names", size=15, color=BLUE, bold=True)
    return fig


@figure("adv_04_count")
def counting():
    fig, ax = canvas(10, 3.8)
    steps = ("Yes", "No", "Yes", "Maybe", "Yes")
    color = {"Yes": BLUE, "No": GREEN, "Maybe": PURPLE}
    counts = {}
    label(ax, 0.2, 3.35, "next\nanswer", size=14, color=GREY, ha="left")
    label(ax, 0.2, 2.08, "counts\nafterwards", size=14, color=GREY, ha="left")
    for i, answer in enumerate(steps):
        x = 1.6 + i * 1.68
        counts[answer] = counts.get(answer, 0) + 1
        box(ax, x, 3.05, 1.45, 0.6, answer, color=color[answer], fill=color[answer], text_color=WHITE, bold=True)
        arrow(ax, (x + 0.72, 2.98), (x + 0.72, 2.45), color=AMBER, lw=2.5)
        for j, (key, n) in enumerate(counts.items()):
            hit = key == answer
            box(ax, x, 1.8 - j * 0.68, 0.98, 0.56, key, color=AMBER if hit else GREY, size=14,
                bold=hit, lw=2.5 if hit else 1.2)
            box(ax, x + 1.0, 1.8 - j * 0.68, 0.45, 0.56, n, color=AMBER if hit else GREY, size=15,
                bold=hit, lw=2.5 if hit else 1.2)
    return fig


@figure("adv_04_group")
def grouping():
    fig, ax = canvas(10, 3.9)
    rows = (("Alice", "Engineering", "75,000"), ("Bob", "Marketing", "65,000"),
            ("Charlie", "Engineering", "80,000"), ("Diana", "Sales", "60,000"),
            ("Eve", "Engineering", "90,000"), ("Frank", "Marketing", "70,000"))
    color = {"Engineering": BLUE, "Marketing": AMBER, "Sales": GREEN}
    table(ax, 0.2, 3.65, ["name", "department", "salary"], rows, col_w=(1.15, 1.6, 1.15), row_h=0.49,
          color=GREY, size=13.5, row_colors=[color[r[1]] for r in rows])
    arrow(ax, (4.25, 1.95), (5.0, 1.95), color=INK, lw=3)
    label(ax, 4.62, 2.3, "group", size=14, bold=True)
    for i, dept in enumerate(color):
        y = 2.75 - i * 1.13
        c = color[dept]
        box(ax, 5.15, y, 1.55, 0.7, dept, color=c, fill=c, text_color=WHITE, bold=True, size=14)
        arrow(ax, (6.74, y + 0.35), (7.08, y + 0.35), color=c)
        for j, salary in enumerate(r[2] for r in rows if r[1] == dept):
            box(ax, 7.15 + j * 0.93, y, 0.89, 0.7, salary, color=c, size=13)
    return fig


@figure("adv_04_json")
def json_round_trip():
    fig, ax = canvas(10, 3.0)
    label(ax, 1.95, 2.6, "Python dictionary", color=BLUE, bold=True)
    label(ax, 8.05, 2.6, "JSON: plain text", color=GREEN, bold=True)
    code = '{"name": "Alice",\n "gpa": 3.8}'
    box(ax, 0.3, 0.95, 3.3, 1.3, "", color=BLUE)
    label(ax, 0.62, 1.6, code, mono=True, size=17, ha="left")
    box(ax, 6.4, 0.95, 3.3, 1.3, "", color=GREEN)
    label(ax, 6.6, 1.6, "'{\"name\": \"Alice\",\n  \"gpa\": 3.8}'", mono=True, size=17, ha="left")
    arrow(ax, (3.8, 1.95), (6.2, 1.95), color=GREEN, lw=3)
    label(ax, 5.0, 2.25, "json.dumps()", mono=True, bold=True, color=GREEN, size=15)
    arrow(ax, (6.2, 1.25), (3.8, 1.25), color=BLUE, lw=3)
    label(ax, 5.0, 0.95, "json.loads()", mono=True, bold=True, color=BLUE, size=15)
    label(ax, 1.95, 0.5, "work with it", color=GREY, size=15)
    label(ax, 8.05, 0.5, "send it, save it", color=GREY, size=15)
    return fig
