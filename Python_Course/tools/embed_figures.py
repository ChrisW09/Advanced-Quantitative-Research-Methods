"""Draw the course diagrams and write them into the notebooks that show them.

    python3 Python_Course/tools/embed_figures.py                every diagram
    python3 Python_Course/tools/embed_figures.py intro_02       one notebook's diagrams
    python3 Python_Course/tools/embed_figures.py --preview DIR  only save PNGs to DIR

The diagrams are drawn by the modules in tools/figures/. A notebook shows one in
a markdown cell of its own, which carries the diagram's name in its metadata:
{"figure": "intro_02_index"}. The picture itself is stored inside the notebook,
because Colab opens a notebook without the files around it.
"""

from __future__ import annotations

import argparse
import base64
import html
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import figures  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import nbformat  # noqa: E402
from PIL import Image  # noqa: E402

COURSE = HERE.parent
DPI = 130
SHOWN_AT = 82  # pixels per inch on the page


def small_png(data: bytes, colours: int = 96) -> bytes:
    """Reduce a PNG to a palette: these flat drawings shrink to about a third."""
    image = Image.open(io.BytesIO(data)).convert("RGB")
    image = image.quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = io.BytesIO()
    image.save(out, "PNG", optimize=True)
    return out.getvalue()


def img_tag(png: bytes, alt: str, width: int) -> str:
    # One unbroken base64 line: Colab does not accept line breaks inside it.
    data = base64.b64encode(png).decode()
    return f'<img alt="{html.escape(alt, quote=True)}" width="{width}" src="data:image/png;base64,{data}">'


def draw(name: str) -> tuple[bytes, int]:
    """Return (PNG bytes, display width in pixels) for one registered figure."""
    with plt.rc_context(figures.STYLE):
        fig = figures.REGISTRY[name]()
        raw = io.BytesIO()
        fig.savefig(raw, format="png", dpi=DPI)
        width = int(fig.get_figwidth() * SHOWN_AT)
        plt.close(fig)
    return small_png(raw.getvalue()), width


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("module", nargs="?", help="e.g. intro_02 or adv_06; default: all")
    ap.add_argument("--preview", type=Path, metavar="DIR", help="save PNGs, leave the notebooks alone")
    args = ap.parse_args()

    names = figures.load_all(args.module)
    pictures = {name: draw(name) for name in names}
    if args.preview:
        args.preview.mkdir(parents=True, exist_ok=True)
        for name, (png, _) in pictures.items():
            (args.preview / f"{name}.png").write_bytes(png)
            print(f"{len(png) / 1024:5.0f} KB  {name}")
        return 0

    used = set()
    for path in sorted(COURSE.glob("*/0*/*.ipynb")):
        nb = nbformat.read(path, as_version=4)
        changed = False
        for cell in nb.cells:
            name = cell.metadata.get("figure")
            if name not in pictures:
                continue
            used.add(name)
            alt = cell.metadata.get("figure_alt", name)
            source = img_tag(*(pictures[name][0], alt, pictures[name][1]))
            if cell.source != source:
                cell.source, changed = source, True
        if changed:
            nbformat.write(nb, path)
            print(f"updated  {path.relative_to(COURSE)}")
    for name in sorted(set(pictures) - used):
        print(f"unused   {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
