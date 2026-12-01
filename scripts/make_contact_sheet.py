#!/usr/bin/env python3
"""Stitch generated images into labeled 5x5 contact sheets for rapid visual QA.

Requires Pillow: pip install Pillow

Usage:
    python3 scripts/make_contact_sheet.py generated_images/ out_sheets/
    python3 scripts/make_contact_sheet.py generated_images/ out_sheets/ --catalog catalog.json --cols 5 --rows 5
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def discover_images(images_dir: Path, catalog_path: Path | None) -> list[tuple[str, Path]]:
    if catalog_path and catalog_path.exists():
        raw = json.loads(catalog_path.read_text(encoding="utf-8"))
        items = raw["items"] if isinstance(raw, dict) and "items" in raw else raw
        discovered: list[tuple[str, Path]] = []
        for item in items:
            iid = item["id"]
            track = str(item.get("track", ""))[:22]
            candidates = [
                images_dir / f"{iid:03d}",
                images_dir / f"{iid:02d}",
                images_dir / str(iid),
            ]
            found: Path | None = None
            for sub in candidates:
                if sub.is_dir():
                    imgs = sorted(p for p in sub.iterdir() if p.suffix.lower() in IMAGE_EXTS)
                    if imgs:
                        found = imgs[0]
                        break
            if not found:
                for ext in IMAGE_EXTS:
                    for stem in (f"{iid:03d}", f"{iid:02d}", str(iid)):
                        p = images_dir / f"{stem}{ext}"
                        if p.is_file():
                            found = p
                            break
                    if found:
                        break
            if found:
                discovered.append((f"#{iid:03d} {track}".strip(), found))
        if discovered:
            return discovered

    flat = sorted(p for p in images_dir.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
    return [(p.relative_to(images_dir).as_posix()[:28], p) for p in flat]


def main() -> int:
    parser = argparse.ArgumentParser(description="Create labeled contact sheets from generated images.")
    parser.add_argument("images_dir", type=Path, help="Directory containing generated images")
    parser.add_argument("output_dir", type=Path, help="Directory to save contact sheet JPEGs")
    parser.add_argument("--catalog", type=Path, help="Optional catalog.json for ordered ID + track labels")
    parser.add_argument("--cols", type=int, default=5, help="Columns per sheet (default: 5)")
    parser.add_argument("--rows", type=int, default=5, help="Rows per sheet (default: 5)")
    parser.add_argument("--cell-width", type=int, default=360, help="Cell width in pixels (default: 360)")
    parser.add_argument("--cell-height", type=int, default=400, help="Cell height in pixels (default: 400)")
    args = parser.parse_args()

    entries = discover_images(args.images_dir, args.catalog)
    if not entries:
        print(f"No images found under {args.images_dir}", file=sys.stderr)
        return 1

    args.output_dir.mkdir(parents=True, exist_ok=True)
    per_sheet = args.cols * args.rows
    w, h = args.cell_width, args.cell_height

    sheet_count = 0
    for start in range(0, len(entries), per_sheet):
        chunk = entries[start : start + per_sheet]
        canvas = Image.new("RGB", (w * args.cols, h * args.rows), (24, 24, 28))
        draw = ImageDraw.Draw(canvas)

        for idx, (label, img_path) in enumerate(chunk):
            r, c = divmod(idx, args.cols)
            x0, y0 = c * w, r * h
            with Image.open(img_path) as raw_im:
                im = raw_im.convert("RGB")
                im.thumbnail((w - 12, h - 44))
                canvas.paste(im, (x0 + (w - im.width) // 2, y0 + 36 + (h - 44 - im.height) // 2))
            draw.rectangle([x0, y0, x0 + w, y0 + 32], fill=(16, 16, 20))
            draw.text((x0 + 6, y0 + 8), label, fill=(240, 240, 245))

        sheet_count += 1
        out_path = args.output_dir / f"sheet_{sheet_count:02d}.jpg"
        canvas.save(out_path, quality=82)

    print(f"Created {sheet_count} contact sheet(s) for {len(entries)} images in {args.output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
