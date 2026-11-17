#!/usr/bin/env python3
"""ProofBench icon slicer — Iconix pack production.

Slices an icon sheet (an equal grid, e.g. the house 3x4 sheet of 12) into
individual PNGs, named, with optional resized exports per size.

Usage:
  python tools/icon_slice.py SHEET.png --rows 4 --cols 3 --preset app12 \
      --out sliced/ [--sizes 1024,512,192]
Names default to icon-01, icon-02, ... (row-major). --names a,b,c overrides.
Grid cells use floor division; any remainder pixels at the right/bottom
edge of the sheet are left out of the last column/row.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

APP12 = ["phone", "messages", "camera", "settings", "photos", "maps",
         "mail", "calendar", "clock", "music", "safari", "app-store"]
PRESETS = {"app12": APP12}


def slice_sheet(sheet_path: str, rows: int, cols: int, out_dir: str,
                names: list[str] | None = None, sizes: list[int] = ()) -> list[str]:
    from PIL import Image
    if rows < 1 or cols < 1:
        raise ValueError("rows and cols must be >= 1")
    count = rows * cols
    if names is not None and len(names) != count:
        raise ValueError(f"need exactly {count} names for a {rows}x{cols} grid, got {len(names)}")
    if names is None:
        names = [f"icon-{i + 1:02d}" for i in range(count)]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    with Image.open(sheet_path) as im:
        im = im.convert("RGBA")
        cell_w = im.width // cols
        cell_h = im.height // rows
        if cell_w < 1 or cell_h < 1:
            raise ValueError("sheet is smaller than the grid")
        for r in range(rows):
            for c in range(cols):
                idx = r * cols + c
                cell = im.crop((c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h))
                p = out / f"{names[idx]}.png"
                cell.save(p)
                written.append(str(p))
                for s in sizes:
                    sub = out / str(s)
                    sub.mkdir(exist_ok=True)
                    resized = cell.resize((s, s), Image.LANCZOS)
                    rp = sub / f"{names[idx]}.png"
                    resized.save(rp)
                    written.append(str(rp))
    return written


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="ProofBench icon slicer (Iconix)")
    ap.add_argument("sheet")
    ap.add_argument("--rows", type=int, required=True)
    ap.add_argument("--cols", type=int, required=True)
    ap.add_argument("--out", default="sliced")
    ap.add_argument("--names", default=None, help="comma-separated names, row-major")
    ap.add_argument("--preset", default=None, choices=sorted(PRESETS))
    ap.add_argument("--sizes", default="", help="comma-separated square sizes to also export")
    args = ap.parse_args(argv)
    names = None
    if args.names:
        names = [n.strip() for n in args.names.split(",") if n.strip()]
    elif args.preset:
        names = PRESETS[args.preset]
    sizes = [int(s) for s in args.sizes.split(",") if s.strip()]
    written = slice_sheet(args.sheet, args.rows, args.cols, args.out, names, sizes)
    for p in written:
        print(p)
    print(f"{len(written)} files written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
