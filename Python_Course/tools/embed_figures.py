"""Draw the course diagrams and write them into the notebooks that show them.

    python3 Python_Course/tools/embed_figures.py                every diagram
    python3 Python_Course/tools/embed_figures.py intro_02       one notebook's diagrams
    python3 Python_Course/tools/embed_figures.py --preview DIR  only save PNGs to DIR

The diagrams are drawn by the modules in tools/figures/. A notebook shows one in
a markdown cell of its own, which carries the diagram's name in its metadata:
{"figure": "intro_02_index"}. The picture itself is stored inside the notebook,
because Colab opens a notebook without the files around it. The pictures in the
README files (IN_README) are ordinary files in Python_Course/images/.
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
from PIL import Image, ImageChops, ImageDraw  # noqa: E402

COURSE = HERE.parent
SHOWN_AT = 82  # pixels per inch on the page
DPI = 2 * SHOWN_AT  # twice as many in the file, so the picture is sharp on every screen
MARGIN = 0.25  # inches of space around a diagram
IMAGES = COURSE / "images"
IN_README = ["readme_banner", "readme_map", "intro_02_dict", "intro_03_for", "adv_07_groupby", "adv_13_kfold",
             "adv_12_fit", "adv_13_pipeline"]


def even_margins(image: Image.Image) -> Image.Image:
    """Centre the drawing and give it the same space above and below."""
    if image.getpixel((0, 0)) != (255, 255, 255):
        return image  # a picture with a coloured background fills its canvas
    left, top, right, bottom = ImageChops.invert(image).getbbox()
    margin = round(MARGIN * DPI)
    width = max(image.width, right - left + 2 * margin)
    page = Image.new("RGB", (width, bottom - top + 2 * margin), "white")
    page.paste(image.crop((left, top, right, bottom)), ((width - (right - left)) // 2, margin))
    return page


def small_png(image: Image.Image, colours: int = 96, corner: int = 20) -> bytes:
    """A small PNG with few colours and round corners, which look good on dark pages too."""
    image = image.convert("RGB").quantize(colours - 1, method=Image.Quantize.MEDIANCUT,
                                          dither=Image.Dither.NONE)
    clear = colours - 1  # one extra colour, for the transparent corners
    image.putpalette((image.getpalette() + [255] * 768)[:3 * clear] + [255, 255, 255])
    inside = Image.new("1", image.size, 0)
    ImageDraw.Draw(inside).rounded_rectangle((0, 0, image.width - 1, image.height - 1), corner, fill=1)
    image.paste(clear, mask=ImageChops.invert(inside.convert("L")).convert("1"))
    out = io.BytesIO()
    image.save(out, "PNG", optimize=True, transparency=clear)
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
        plt.close(fig)
    image = even_margins(Image.open(raw).convert("RGB"))
    return small_png(image), image.width * SHOWN_AT // DPI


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
    IMAGES.mkdir(exist_ok=True)
    for name in set(IN_README) & set(pictures):
        used.add(name)
        path = IMAGES / f"{name}.png"
        if not path.exists() or path.read_bytes() != pictures[name][0]:
            path.write_bytes(pictures[name][0])
            print(f"updated  {path.relative_to(COURSE)}")
    for name in sorted(set(pictures) - used):
        print(f"unused   {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
