"""One module per notebook: intro_NN.py for the introduction, adv_NN.py for the advanced track."""

from __future__ import annotations

import importlib
import pkgutil

from .common import REGISTRY, STYLE  # noqa: F401


def load_all(only: str | None = None) -> dict:
    """Import the figure modules (all, or just one) and return name -> function."""
    for info in pkgutil.iter_modules(__path__):
        if info.name != "common" and (only is None or info.name == only):
            importlib.import_module(f"{__name__}.{info.name}")
    return REGISTRY
