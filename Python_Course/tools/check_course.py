"""Run every notebook of the Python course, and every solution inside it.

    python3 Python_Course/tools/check_course.py                     all notebooks
    python3 Python_Course/tools/check_course.py PATH [PATH ...]     only these
    python3 Python_Course/tools/check_course.py --jobs 6            more in parallel
    python3 Python_Course/tools/check_course.py --write PATH ...    refresh the outputs

For each notebook four things are checked:

* every code cell runs without an error, from top to bottom (Run all);
* every solution hidden in a <details> block runs too, at the place where a
  student would try it. Each solution runs on a copy of the variables, so one
  that only works after another solution has been run is reported. Where a
  solution states its output ("Output:" plus a text block), the statement is
  compared with what the code really prints;
* the notebook still works when a student types every solution into it, so no
  solution overwrites a variable that a later cell needs;
* every link to another notebook points to a file that exists, and still works
  in a copy that a student has saved in Google Drive (so it is not relative).

Without --write nothing is changed. With --write, the outputs of all cells, and
the output and charts shown below each solution, are replaced by fresh ones. Use
it after editing a notebook, then look at the result.

A code block that is not meant to run is marked with ```python no-run. Where the
output differs from run to run, write "Output (yours will differ):" instead of
"Output:"; such a block is neither compared nor replaced.

Needs nbclient, nbformat and ipykernel; --write also needs Pillow and matplotlib.
"""

from __future__ import annotations

import argparse
import base64
import copy
import io
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "LOKY_MAX_CPU_COUNT"):
    os.environ.setdefault(_var, "2")  # several notebooks run side by side
os.environ.setdefault("PYDEVD_DISABLE_FILE_VALIDATION", "1")  # no debugger notes from older kernels

import nbformat  # noqa: E402
from nbclient import NotebookClient  # noqa: E402

COURSE = Path(__file__).resolve().parents[1]
CELL_TIMEOUT_S = 240

REPOSITORY = "ChrisW09/Advanced-Quantitative-Research-Methods"

DETAILS = re.compile(r"<details>.*?</details>", re.S)
CHART_ALT = "Chart produced by the solution"
# A code block, and what the solution shows directly below it.
BLOCK = re.compile(
    r"^```python[ \t]*(?P<skip>no-run)?[ \t]*\n(?P<code>.*?)^```[ \t]*$"
    r"(?P<varies>\n+Output \([^)\n]*\):)?"
    r"(?:\n+Output:[ \t]*\n+```text\n(?P<stated>.*?)^```[ \t]*$)?"
    rf"(?P<charts>(?:\n+<img alt=\"{CHART_ALT}\"[^>]*>)*)", re.S | re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)|href=\"([^\"]+)\"")

# Runs a solution on a copy of the notebook's variables, and shows the value of
# its last line the way a notebook cell does. The blocks of one solution share
# their variables, like cells that are run one after the other.
RUNNER = '''
def __new_solution():
    import copy, types
    from IPython.display import display
    names = {}
    for key, value in list(globals().items()):
        if key.startswith("_") or key in ("In", "Out", "exit", "quit", "get_ipython"):
            continue
        if not isinstance(value, (types.ModuleType, types.FunctionType, type)):
            try:
                value = copy.deepcopy(value)
            except Exception:
                pass
        names[key] = value
    names["__name__"] = "__main__"
    names["display"] = display
    return names


def __run_solution(__source, names):
    import ast
    from IPython.display import display
    tree = ast.parse(__source)
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    exec(compile(tree, "<solution>", "exec"), names)
    if last is not None:
        value = eval(compile(ast.Expression(last.value), "<solution>", "eval"), names)
        if value is not None and not __source.rstrip().endswith(";"):
            import sys
            if "pandas" in sys.modules:  # a table is text here: do not break its rows
                with sys.modules["pandas"].option_context("display.width", 110):
                    display(value)
            else:
                display(value)
'''


def printed(outputs) -> str:
    """The text a cell shows, in order, without pictures."""
    parts = []
    for out in outputs:
        if out.output_type == "stream" and out.name == "stdout":
            parts.append(out.text)
        elif out.output_type in ("display_data", "execute_result") and "image/png" not in out.data:
            parts.append(out.data.get("text/plain", "") + "\n")
    return "".join(parts).rstrip()


def tidy(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip("\n").splitlines())


def same(stated: str, shown: str) -> bool:
    """Equal, apart from the name of a text column: "object" before pandas 3, "str" since."""
    if tidy(stated) == tidy(shown):
        return True
    text_dtype = re.compile(r"\b(?:object|str)$", re.M)
    if not text_dtype.search(tidy(stated)):
        return False
    a, b = (re.sub(r" +", " ", text_dtype.sub("text", tidy(t))) for t in (stated, shown))
    return a == b


def execute(cells, folder: Path):
    nb = nbformat.v4.new_notebook(cells=cells)
    NotebookClient(nb, timeout=CELL_TIMEOUT_S, kernel_name="python3", allow_errors=True,
                   extra_arguments=["--IPKernelApp.log_level=40"],  # errors only
                   resources={"metadata": {"path": str(folder)}}).execute()
    return nb.cells


def with_solutions(cells):
    """The notebook as a list of code cells, with each solution placed where it stands.

    Also returns where to find the solutions: position -> (cell index, block match).
    """
    run, found = [nbformat.v4.new_code_cell(RUNNER)], {}
    for i, cell in enumerate(cells):
        if cell.cell_type == "code":
            run.append(copy.deepcopy(cell))
            continue
        for details in DETAILS.finditer(cell.source):
            blocks = [b for b in BLOCK.finditer(cell.source, details.start(), details.end()) if not b["skip"]]
            for first, block in enumerate(blocks):
                start = "" if first else "__names = __new_solution()\n"
                found[len(run)] = (i, block)
                run.append(nbformat.v4.new_code_cell(f"{start}__run_solution({block['code']!r}, __names)"))
    return run, found


def dead_links(cells) -> list[str]:
    """Links that lead nowhere, or that stop working in a copy saved in Google Drive."""
    dead = []
    for i, cell in enumerate(cells):
        if cell.cell_type != "markdown":
            continue
        prose = re.sub(r"^```.*?^```|data:image/[^\"]+", "", cell.source, flags=re.S | re.M)
        for target in (a or b for a, b in LINK.findall(prose)):
            if re.match(r"#|mailto:|data:", target) or not target:
                continue
            if not target.startswith("http"):
                dead.append(f"cell {i}: relative link {target}")
            elif inside := re.search(rf"{REPOSITORY}/(?:blob|tree)/main/([^#?]+)", target):
                if not (COURSE.parent / inside[1]).exists():
                    dead.append(f"cell {i}: no such file: {inside[1]}")
    return dead


def failure(outputs) -> str | None:
    for out in outputs:
        if out.output_type == "error":
            return f"{out.ename}: {out.evalue.splitlines()[0] if out.evalue else ''}"
    return None


def check(path: Path) -> tuple[Path, float, int, list[str]]:
    started = time.monotonic()
    nb = nbformat.read(path, as_version=4)
    problems, n_solutions = dead_links(nb.cells), 0
    try:
        # 1. Run all, exactly as stored.
        plain = execute(copy.deepcopy(nb.cells), path.parent)
        for i, cell in enumerate(plain):
            if cell.cell_type == "code" and (error := failure(cell.outputs)):
                problems.append(f"cell {i}: {error}")
        # 2. The same again, with each solution run where it stands.
        cells, found = with_solutions(nb.cells)
        if found:
            own = [i for i, cell in enumerate(nb.cells) if cell.cell_type == "code"]
            position_of = dict(zip((p for p in range(1, len(cells)) if p not in found), own))
            done = execute(cells, path.parent)
            n_solutions = sum(cells[position].source.startswith("__names") for position in found)
            for position, (i, block) in found.items():
                if error := failure(done[position].outputs):
                    problems.append(f"solution in cell {i}: {error}")
                elif block["stated"] is not None and not same(block["stated"], printed(done[position].outputs)):
                    problems.append(f"solution in cell {i}: prints something else than it states")
            # 3. Once more, with the solutions typed into the notebook, without a copy.
            for position, (_, block) in found.items():
                cells[position] = nbformat.v4.new_code_cell(block["code"])
            typed = execute(cells, path.parent)
            for position, i in position_of.items():
                before, again, now = (printed(c.outputs) for c in (plain[i], done[position], typed[position]))
                if (error := failure(typed[position].outputs)) and not failure(plain[i].outputs):
                    problems.append(f"cell {i}, after solving the exercises above it: {error}")
                elif before == again != now:  # a cell that varies by itself tells us nothing
                    problems.append(f"cell {i} prints something else after solving the exercises above it")
    except Exception as exc:  # noqa: BLE001 -- name the notebook, never stop the sweep
        problems.append(f"could not run: {type(exc).__name__}: {str(exc)[:200]}")
    return path, time.monotonic() - started, n_solutions, problems


def shown_below(outputs) -> str:
    """What a solution shows, as the markdown that goes below its code."""
    from PIL import Image

    import embed_figures

    parts = []
    if text := tidy(printed(outputs)):
        parts.append(f"Output:\n\n```text\n{text}\n```")
    for out in outputs:
        if out.output_type in ("display_data", "execute_result") and "image/png" in out.data:
            png = Image.open(io.BytesIO(base64.b64decode(out.data["image/png"])))
            shown = out.metadata.get("image/png", {}).get("width", png.width)
            width = min(shown, 680)
            parts.append(embed_figures.img_tag(embed_figures.small_png(png, 64), CHART_ALT, width))
    return "\n\n".join(parts)


def merged(outputs) -> list:
    """Join pieces of printed text that the kernel happened to send separately."""
    joined = []
    for out in outputs:
        if out.output_type == "stream" and joined and joined[-1].get("name") == out.name:
            joined[-1].text += out.text
        else:
            joined.append(out)
    return joined


def lighter(outputs) -> None:
    """Store charts with 200 colours: no visible difference, but much smaller files."""
    from PIL import Image

    import embed_figures

    for out in outputs:
        if out.output_type in ("display_data", "execute_result") and "image/png" in out.data:
            png = Image.open(io.BytesIO(base64.b64decode(out.data["image/png"])))
            out.data["image/png"] = base64.b64encode(embed_figures.small_png(png, 200)).decode()


def write(path: Path) -> tuple[Path, float, int, list[str]]:
    """Store fresh outputs in the cells and in the solutions of one notebook."""
    started = time.monotonic()
    nb = nbformat.read(path, as_version=4)
    problems, n_solutions, broken = dead_links(nb.cells), 0, False
    cells, found = with_solutions(nb.cells)
    done = execute(cells, path.parent)
    for position, (i, block) in reversed(found.items()):  # from the end, so that positions stay valid
        n_solutions += cells[position].source.startswith("__names")
        if error := failure(done[position].outputs):
            problems.append(f"solution in cell {i}: {error}")
            broken = True
        elif not block["varies"]:
            source, below = nb.cells[i].source, shown_below(done[position].outputs)
            code = f"```python\n{block['code']}```"
            rest = source[block.end():]
            if below:
                rest = "\n\n" + rest.lstrip("\n")
            nb.cells[i].source = source[:block.start()] + code + ("\n\n" + below if below else "") + rest
    fresh = execute(copy.deepcopy(nb.cells), path.parent)
    for i, cell in enumerate(fresh):
        cell.metadata.pop("execution", None)
        if cell.cell_type == "code":
            cell.outputs = merged(cell.outputs)
            lighter(cell.outputs)
            if error := failure(cell.outputs):
                problems.append(f"cell {i}: {error}")
                broken = True
            problems += [f"cell {i} warns: {out.text.strip()[:200]}" for out in cell.outputs
                         if out.output_type == "stream" and out.name == "stderr"]
    if broken:
        problems.append("nothing was stored, because of the errors above")
    else:
        nb.cells = fresh
        nbformat.write(nb, path)
    return path, time.monotonic() - started, n_solutions, problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notebooks", nargs="*", type=Path)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--write", action="store_true", help="store fresh outputs in the notebooks")
    args = ap.parse_args()
    paths = [p.resolve() for p in args.notebooks] or sorted(COURSE.glob("*/0*/*.ipynb"))

    n_bad = n_solutions = 0
    with ProcessPoolExecutor(args.jobs) as pool:
        for job in as_completed([pool.submit(write if args.write else check, p) for p in paths]):
            path, seconds, solved, problems = job.result()
            n_bad += bool(problems)
            n_solutions += solved
            name = "/".join(path.parts[-3:])
            print(f"{'FAIL' if problems else 'ok  '} {seconds:5.1f}s  {solved:3d} solutions  {name}", flush=True)
            for problem in problems:
                print(f"         {problem}")
    print(f"\n{len(paths)} notebooks, {n_solutions} solutions, {n_bad} notebook(s) with problems")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
