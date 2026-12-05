"""Create the folder and file layout of the dehaze-dcp repository.

Usage:
    python setup_repo.py              # creates ./dehaze-dcp
    python setup_repo.py my-folder    # creates ./my-folder

Only empty folders and empty files are created. Existing files are never
overwritten, so running it twice is safe.
"""
import sys
from pathlib import Path

FILES = [
    "README.md",
    "requirements.txt",
    ".gitignore",
    # algorithms (pure functions)
    "src/dehaze/__init__.py",
    "src/dehaze/dcp.py",
    "src/dehaze/guided_filter.py",
    "src/dehaze/clahe.py",
    "src/dehaze/haze_synth.py",
    "src/dehaze/metrics.py",
    "src/dehaze/io_utils.py",
    # configuration
    "configs/default.yaml",
    # data split lists (images themselves go to data/raw)
    "data/splits/dev.txt",
    "data/splits/test.txt",
    # experiment scripts
    "scripts/make_splits.py",
    "scripts/param_sweep.py",
    "scripts/evaluate.py",
    "scripts/make_figures.py",
    # demo
    "app/demo.py",
    # tests
    "tests/test_dcp.py",
    "tests/test_guided_filter.py",
    "tests/test_metrics.py",
    # notebooks
    "notebooks/exploration.ipynb",
]

# Folders that start empty; a .gitkeep file lets git track them.
EMPTY_DIRS = [
    "data/raw",
    "results",
    "report/week1/figures",
    "report/week2/figures",
    "report/final/figures",
    "report/slides",
]


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "dehaze-dcp")
    created = 0

    for rel in FILES:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            # An empty .ipynb is not a valid notebook, so give it a minimal one.
            content = ('{"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}\n'
                       if path.suffix == ".ipynb" else "")
            path.write_text(content, encoding="utf-8")
            created += 1

    for rel in EMPTY_DIRS:
        keep = root / rel / ".gitkeep"
        keep.parent.mkdir(parents=True, exist_ok=True)
        if not keep.exists():
            keep.touch()
            created += 1

    print(f"Repository layout ready in '{root.resolve()}' ({created} new files).")
    for path in sorted(root.rglob("*")):
        depth = len(path.relative_to(root).parts) - 1
        print("    " * depth + path.name + ("/" if path.is_dir() else ""))


if __name__ == "__main__":
    main()
