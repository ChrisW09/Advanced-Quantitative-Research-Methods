"""Run every notebook of the Python course, and every solution inside it.

    python3 Python_Course/tools/check_course.py                     all notebooks
    python3 Python_Course/tools/check_course.py PATH [PATH ...]     only these
    python3 Python_Course/tools/check_course.py --jobs 6            more in parallel

For each notebook two things are checked:

* every code cell runs without an error, from top to bottom (Run all);
* every solution hidden in a <details> block runs too, at the place where a
  student would try it. Each solution runs on a copy of the variables, so one
  that only works after another solution has been run is reported. Where a
  solution states its output ("Output:" plus a text block), the statement is
  compared with what the code really prints.

A code block that is not meant to run is marked with ```python no-run.
Nothing is written back. Needs nbclient, nbformat and ipykernel.
"""

from __future__ import annotations

import argparse
import copy
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "LOKY_MAX_CPU_COUNT"):
    os.environ.setdefault(_var, "2")  # several notebooks run side by side

import nbformat  # noqa: E402
from nbclient import NotebookClient  # noqa: E402

COURSE = Path(__file__).resolve().parents[1]
CELL_TIMEOUT_S = 240

DETAILS = re.compile(r"<details>.*?</details>", re.S)
BLOCK = re.compile(r"^```python[ \t]*(no-run)?[ \t]*\n(.*?)^```", re.S | re.M)
OUTPUT = re.compile(r"^Output:\s*\n+```text\n(.*?)^```", re.S | re.M)

# Runs a solution on a copy of the notebook's variables, and shows the value of
# its last line the way a notebook cell does.
RUNNER = '''
def __run_solution(__source):
    import ast, copy, types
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
    tree = ast.parse(__source)
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    exec(compile(tree, "<solution>", "exec"), names)
    if last is not None:
        value = eval(compile(ast.Expression(last.value), "<solution>", "eval"), names)
        if value is not None and not __source.rstrip().endswith(";"):
            display(value)
'''


def solutions_in(source: str) -> list[tuple[str, str | None]]:
    """The runnable code blocks of a markdown cell's solutions, with stated output."""
    found = []
    for details in DETAILS.findall(source):
        blocks = [code for skip, code in BLOCK.findall(details) if not skip]
        stated = OUTPUT.search(details)
        # A solution shown in several blocks is one program, read top to bottom.
        if blocks:
            found.append(("\n".join(blocks), stated.group(1).rstrip() if stated else None))
    return found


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


def failure(outputs) -> str | None:
    for out in outputs:
        if out.output_type == "error":
            return f"{out.ename}: {out.evalue.splitlines()[0] if out.evalue else ''}"
    return None


def check(path: Path) -> tuple[Path, float, int, list[str]]:
    started = time.monotonic()
    nb = nbformat.read(path, as_version=4)
    problems, n_solutions = [], 0
    try:
        # 1. Run all, exactly as stored.
        for i, cell in enumerate(execute(copy.deepcopy(nb.cells), path.parent)):
            if cell.cell_type == "code" and (error := failure(cell.outputs)):
                problems.append(f"cell {i}: {error}")
        # 2. The same again, with each solution run where it stands.
        cells, stated_by_position = [nbformat.v4.new_code_cell(RUNNER)], {}
        for i, cell in enumerate(nb.cells):
            if cell.cell_type == "code":
                cells.append(copy.deepcopy(cell))
            for code, stated in solutions_in(cell.source) if cell.cell_type == "markdown" else ():
                stated_by_position[len(cells)] = (i, stated)
                cells.append(nbformat.v4.new_code_cell(f"__run_solution({code!r})"))
        if stated_by_position:
            done = execute(cells, path.parent)
            for position, (i, stated) in stated_by_position.items():
                n_solutions += 1
                if error := failure(done[position].outputs):
                    problems.append(f"solution in cell {i}: {error}")
                elif stated is not None and not same(stated, printed(done[position].outputs)):
                    problems.append(f"solution in cell {i}: prints something else than it states")
    except Exception as exc:  # noqa: BLE001 -- name the notebook, never stop the sweep
        problems.append(f"could not run: {type(exc).__name__}: {str(exc)[:200]}")
    return path, time.monotonic() - started, n_solutions, problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notebooks", nargs="*", type=Path)
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    paths = [p.resolve() for p in args.notebooks] or sorted(COURSE.glob("*/0*/*.ipynb"))

    n_bad = n_solutions = 0
    with ProcessPoolExecutor(args.jobs) as pool:
        for job in as_completed([pool.submit(check, p) for p in paths]):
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
