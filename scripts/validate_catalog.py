#!/usr/bin/env python3
"""Validate batch prompt catalog schema, file integrity, aspect ratios, and cross-batch title uniqueness.

Zero external dependencies (Python 3.9+ standard library only).

Usage:
    python3 scripts/validate_catalog.py path/to/catalog.json
    python3 scripts/validate_catalog.py batch2/catalog.json --existing-catalogs batch1/catalog.json
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

VALID_ASPECT_RATIOS = {"1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"}
VERTICAL_RATIOS = {"2:3", "3:4", "4:5", "9:16"}
HORIZONTAL_RATIOS = {"3:2", "4:3", "5:4", "16:9", "21:9"}
REQUIRED_FIELDS = {"id", "track", "title", "language", "final"}


def load_items(path: Path) -> list[dict]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and isinstance(raw.get("items"), list):
        return raw["items"]
    if isinstance(raw, list):
        return raw
    raise ValueError(f"Unsupported catalog JSON structure in {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a prompt batch catalog.json file.")
    parser.add_argument("catalog", type=Path, help="Path to catalog.json")
    parser.add_argument("--base-dir", type=Path, help="Base directory for relative prompt paths (defaults to catalog parent)")
    parser.add_argument(
        "--existing-catalogs",
        type=Path,
        nargs="*",
        default=[],
        help="Optional prior catalog.json files to check for cross-batch duplicate titles",
    )
    args = parser.parse_args()

    items = load_items(args.catalog)
    base_dir = args.base_dir or args.catalog.parent

    existing_titles: set[str] = set()
    for prev in args.existing_catalogs:
        for it in load_items(prev):
            t = str(it.get("title", "")).strip().lower()
            if t:
                existing_titles.add(t)

    errors: list[str] = []
    seen_ids: set[int | str] = set()
    seen_titles: set[str] = set()

    lang_counts: Counter[str] = Counter()
    track_counts: Counter[str] = Counter()
    ar_counts: Counter[str] = Counter()
    orient_counts: Counter[str] = Counter()

    for idx, item in enumerate(items):
        missing = REQUIRED_FIELDS - set(item.keys())
        if missing:
            errors.append(f"Item index {idx}: missing required fields {sorted(missing)}")
            continue

        iid = item["id"]
        if iid in seen_ids:
            errors.append(f"Duplicate id: {iid}")
        seen_ids.add(iid)

        title = str(item["title"]).strip()
        norm_title = title.lower()
        if not title:
            errors.append(f"Item #{iid}: empty title")
        elif norm_title in seen_titles:
            errors.append(f"Item #{iid}: duplicate title within batch: {title!r}")
        elif norm_title in existing_titles:
            errors.append(f"Item #{iid}: duplicate title from existing catalog: {title!r}")
        seen_titles.add(norm_title)

        lang = str(item["language"]).strip().lower()
        if lang not in {"en", "zh"}:
            errors.append(f"Item #{iid}: unsupported language {lang!r} (expected 'en' or 'zh')")
        lang_counts[lang] += 1
        track_counts[str(item["track"])] += 1

        finals = item.get("final", [])
        if not isinstance(finals, list) or not finals:
            errors.append(f"Item #{iid}: 'final' must be a non-empty list")
            continue

        for fin in finals:
            rel_path = fin.get("path", "")
            ar = fin.get("aspect_ratio", "")
            if ar not in VALID_ASPECT_RATIOS:
                errors.append(f"Item #{iid}: invalid aspect_ratio {ar!r}")
            else:
                ar_counts[ar] += 1
                if ar in VERTICAL_RATIOS:
                    orient_counts["vertical"] += 1
                elif ar in HORIZONTAL_RATIOS:
                    orient_counts["horizontal"] += 1
                else:
                    orient_counts["square"] += 1

            full_path = base_dir / rel_path
            if not rel_path or not full_path.is_file():
                errors.append(f"Item #{iid}: missing prompt file {full_path}")

    print(f"Catalog: {args.catalog} ({len(items)} items)")
    print(f"  Languages:    {dict(lang_counts)}")
    print(f"  Orientations: {dict(orient_counts)}")
    print(f"  Aspect Ratios:{dict(ar_counts.most_common())}")
    print(f"  Tracks ({len(track_counts)}): {dict(track_counts.most_common())}")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for e in errors[:50]:
            print(f"  - {e}")
        if len(errors) > 50:
            print(f"  ... and {len(errors) - 50} more")
        return 1

    print("\nPASSED: schema, file paths, aspect ratios, and title uniqueness verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
