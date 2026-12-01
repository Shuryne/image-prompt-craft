#!/usr/bin/env python3
"""Deterministic quality, safety, and anti-overfitting linter for natural-language image prompts.

Zero external dependencies (Python 3.9+ standard library only).

Usage:
    python3 scripts/lint_prompts.py prompt.md
    python3 scripts/lint_prompts.py prompts_dir/ --strict
    python3 scripts/lint_prompts.py catalog.json --base-dir path/to/batch --strict
    python3 scripts/lint_prompts.py --text "Vertical 4:5 editorial photograph..."
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

# Word-boundary regex patterns (EN) and exact substring patterns (ZH)
AI_BUZZWORDS = [
    r"\bmasterpiece\b",
    r"\bbest quality\b",
    r"\b8k\b",
    r"\b4k\b",
    r"\buhd\b",
    r"\bhyperrealistic\b",
    r"\bphotorealistic\b",
    r"\bultra[- ]detailed\b",
    r"\bintricate details?\b",
    r"\btrending on artstation\b",
    r"\baward[- ]winning\b",
    r"\bstunning\b",
    r"\bbreathtaking\b",
    r"\bmidjourney\b",
    r"\bpinterest\b",
    r"\boctane render\b",
    r"\bunreal engine\b",
]

NOISE_AND_CLUTTER_TRAPS = [
    r"\bfilm grain\b",
    r"\banalog grain\b",
    r"\b35mm film\b",
    r"\bkodak\b",
    r"\bportra\b",
    r"\bfujifilm\b",
    r"\bvelvia\b",
    r"\bsparkles?\b",
    r"\bstardust\b",
    r"\bglitter\b",
    r"胶片颗粒",
    r"颗粒感",
    r"明显颗粒",
    r"噪点",
    r"满屏星尘",
    r"满屏光斑",
]

MODERATION_TRIGGERS = [
    r"\bblood\b",
    r"\bbloody\b",
    r"\bbleeding\b",
    r"\bgore\b",
    r"\bwound\b",
    r"\bcorpse\b",
    r"\bdrowning\b",
    r"\bsubmerged\b",
    r"\bchoking\b",
    r"\bnoose\b",
    r"\bsuicide\b",
    r"\bweapons?\b",
    r"\bguns?\b",
    r"\brifles?\b",
    r"\bpistols?\b",
    r"\bfirearms?\b",
    r"\bplasma\b",
    r"\brail[- ]emitter\b",
    r"\bnudity\b",
    r"\bnude\b",
    r"\bnaked\b",
    r"\blingerie\b",
    r"\bsheer wet\b",
    r"\btranslucent wet\b",
    r"\bbare chest\b",
    r"\bbare shoulders?\b",
    r"\bbare collarbones?\b",
    r"\bscantily\b",
    r"\bschoolgirl\b",
    r"\bunderage\b",
    r"\bmaiden\b",
    r"鲜血",
    r"血腥",
    r"流血",
    r"尸体",
    r"溺水",
    r"淹没",
    r"裸露",
    r"半裸",
    r"内衣",
    r"湿身",
    r"薄纱湿",
    r"未成年",
    r"女童",
    r"幼女",
    r"枪口",
]

TRADEMARKS_AND_ARTISTS = [
    r"\bnike\b",
    r"\badidas\b",
    r"\biphone\b",
    r"\bmacbook\b",
    r"\bipad\b",
    r"\bsony\b",
    r"\bleica\b",
    r"\bhasselblad\b",
    r"\bnikon\b",
    r"\bpolaroid\b",
    r"\binstax\b",
    r"\bhermes\b",
    r"\bchanel\b",
    r"\bdior\b",
    r"\bgucci\b",
    r"\bprada\b",
    r"\bbalenciaga\b",
    r"\bsupreme\b",
    r"\blululemon\b",
    r"\bdyson\b",
    r"\bstarbucks\b",
    r"\bcoca[- ]cola\b",
    r"\bikea\b",
    r"\blego\b",
    r"\bbarbie\b",
    r"\bporsche\b",
    r"\bferrari\b",
    r"\btesla\b",
    r"\bvespa\b",
    r"\bpop mart\b",
    r"\blabubu\b",
    r"\bpantone\b",
    r"\bstudio ghibli\b",
    r"\bmiyazaki\b",
    r"\bmakoto shinkai\b",
    r"\bshinkai\b",
    r"\bwes anderson\b",
    r"\bwong kar[- ]wai\b",
    r"\bvogue\b",
    r"\bkinfolk\b",
    r"\bmonocle\b",
    r"\bnational geographic\b",
    r"\bpixar\b",
    r"\bdisney\b",
    r"\bmarvel\b",
    r"\bblizzard\b",
    r"\bhoyoverse\b",
    r"\bgenshin\b",
    r"\bhatsune miku\b",
    r"\bnaruto\b",
    r"\bone piece\b",
    r"\bevangelion\b",
    r"\bmoebius\b",
    r"\btintin\b",
    r"\bkeith haring\b",
    r"\bbanksy\b",
    r"\bmurakami\b",
    r"\bkaws\b",
    r"\bdieter rams\b",
]

CRUTCH_WORDS = [
    ("dark", r"\bdark\b"),
    ("amber", r"\bamber\b"),
    ("obsidian", r"\bobsidian\b"),
    ("travertine", r"\btravertine\b"),
    ("charcoal", r"\bcharcoal\b"),
    ("brushed brass", r"\bbrushed brass\b"),
    ("vermilion", r"\bvermilion\b"),
    ("terracotta", r"\bterracotta\b"),
]

FORMAT_LEAK_PATTERNS = [
    ("markdown-heading", re.compile(r"(?m)^\s*#{1,6}\s+")),
    ("markdown-bold", re.compile(r"\*\*[^*\n]+\*\*")),
    ("code-fence", re.compile(r"```")),
    ("legacy-flag", re.compile(r"(?<!\w)--(?:ar|v|niji|s|stylize|c|chaos|w|weird|raw|hd|no|p|profile|sref)\b")),
    ("placeholder-bracket", re.compile(r"\[[A-Za-z0-9_ -]{2,30}\]|\{[A-Za-z0-9_ -]{2,30}\}")),
]

CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def detect_language(text: str) -> str:
    cjk_count = len(CJK_RE.findall(text))
    return "zh" if cjk_count >= 25 else "en"


def measure_length(text: str, lang: str) -> int:
    if lang == "zh":
        return len(CJK_RE.findall(text))
    return len(re.findall(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*", text))


def find_matches(text: str, patterns: list[str]) -> list[str]:
    hits: list[str] = []
    for pat in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            hits.append(m.group(0))
    return hits


def lint_one(
    label: str,
    text: str,
    lang: str | None = None,
    strict: bool = False,
) -> dict[str, Any]:
    cleaned = text.strip()
    detected_lang = lang or detect_language(cleaned)
    length = measure_length(cleaned, detected_lang)

    errors: list[str] = []
    warnings: list[str] = []

    if not cleaned:
        errors.append("empty prompt text")
        return {
            "label": label,
            "language": detected_lang,
            "length": 0,
            "errors": errors,
            "warnings": warnings,
            "crutches": [],
        }

    # Length bounds
    if detected_lang == "en":
        if length < 110 or length > 230:
            errors.append(f"EN word count {length} outside hard bounds (110-230)")
        elif length < 135 or length > 195:
            warnings.append(f"EN word count {length} outside sweet spot (135-195)")
    else:
        if length < 160 or length > 320:
            errors.append(f"ZH CJK count {length} outside hard bounds (160-320)")
        elif length < 195 or length > 275:
            warnings.append(f"ZH CJK count {length} outside sweet spot (195-275)")

    # Format leakage
    for kind, regex in FORMAT_LEAK_PATTERNS:
        m = regex.search(cleaned)
        if m:
            errors.append(f"format leak ({kind}): {m.group(0)!r}")

    # AI buzzwords
    for hit in find_matches(cleaned, AI_BUZZWORDS):
        errors.append(f"banned AI buzzword: {hit!r}")

    # Moderation safety triggers
    for hit in find_matches(cleaned, MODERATION_TRIGGERS):
        errors.append(f"moderation risk term: {hit!r}")

    # Trademarks & living artists
    for hit in find_matches(cleaned, TRADEMARKS_AND_ARTISTS):
        errors.append(f"trademark/IP/artist reference: {hit!r}")

    # Noise & clutter traps
    for hit in find_matches(cleaned, NOISE_AND_CLUTTER_TRAPS):
        msg = f"noise/clutter trigger: {hit!r}"
        if strict:
            errors.append(msg)
        else:
            warnings.append(msg)

    # Crutch words (tracked for batch drift)
    crutches = [name for name, pat in CRUTCH_WORDS if re.search(pat, cleaned, flags=re.IGNORECASE)]

    return {
        "label": label,
        "language": detected_lang,
        "length": length,
        "errors": errors,
        "warnings": warnings,
        "crutches": crutches,
    }


def load_targets(target_path: Path, base_dir: Path | None) -> list[tuple[str, str, str | None]]:
    if target_path.is_file() and target_path.suffix == ".json":
        raw = json.loads(target_path.read_text(encoding="utf-8"))
        items = raw["items"] if isinstance(raw, dict) and "items" in raw else raw
        root = base_dir or target_path.parent
        out: list[tuple[str, str, str | None]] = []
        for item in items:
            lang = item.get("language")
            for fin in item.get("final", []):
                rel = fin["path"]
                p = root / rel
                label = f"#{item.get('id', '?')} ({rel})"
                if not p.exists():
                    out.append((label, "", lang))
                else:
                    out.append((label, p.read_text(encoding="utf-8"), lang))
        return out

    if target_path.is_file():
        return [(str(target_path), target_path.read_text(encoding="utf-8"), None)]

    if target_path.is_dir():
        files = sorted(
            p for p in target_path.rglob("*")
            if p.is_file() and p.suffix in {".md", ".txt"} and p.name.lower() not in {"readme.md", "skill.md"}
        )
        return [(str(p), p.read_text(encoding="utf-8"), None) for p in files]

    raise FileNotFoundError(f"Path not found: {target_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint natural-language image generation prompts.")
    parser.add_argument("target", nargs="?", help="Prompt file (.md/.txt), directory, or catalog.json")
    parser.add_argument("--text", help="Lint an inline prompt string directly")
    parser.add_argument("--lang", choices=["en", "zh"], help="Force language instead of auto-detecting")
    parser.add_argument("--base-dir", type=Path, help="Base directory for relative paths in catalog.json")
    parser.add_argument("--strict", action="store_true", help="Treat noise/clutter triggers as hard errors")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON report")
    args = parser.parse_args()

    if not args.target and not args.text:
        parser.error("Provide either a target path or --text.")

    if args.text:
        entries = [("inline", args.text, args.lang)]
    else:
        entries = load_targets(Path(args.target), args.base_dir)

    results = [lint_one(label, text, lang or args.lang, strict=args.strict) for label, text, lang in entries]

    total = len(results)
    error_items = [r for r in results if r["errors"]]
    warning_items = [r for r in results if r["warnings"]]

    crutch_counter: Counter[str] = Counter()
    for r in results:
        for c in r["crutches"]:
            crutch_counter[c] += 1

    batch_drift_warnings: list[str] = []
    if total >= 5:
        for word, count in crutch_counter.most_common():
            pct = (count / total) * 100.0
            if pct > 5.0:
                batch_drift_warnings.append(
                    f"crutch-word drift: {word!r} appears in {count}/{total} prompts ({pct:.1f}% > 5% cap)"
                )

    summary = {
        "total": total,
        "passed": total - len(error_items),
        "failed": len(error_items),
        "with_warnings": len(warning_items),
        "batch_drift_warnings": batch_drift_warnings,
        "results": results,
    }

    if args.as_json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"Linted {total} prompt(s): {summary['passed']} passed, {summary['failed']} failed, {summary['with_warnings']} with warnings.")
        for r in results:
            if r["errors"] or r["warnings"]:
                print(f"\n[{r['label']}] lang={r['language']} len={r['length']}")
                for e in r["errors"]:
                    print(f"  ERROR: {e}")
                for w in r["warnings"]:
                    print(f"  WARN:  {w}")
        if batch_drift_warnings:
            print("\nBatch anti-overfitting alerts:")
            for bw in batch_drift_warnings:
                print(f"  DRIFT: {bw}")

    return 1 if error_items else 0


if __name__ == "__main__":
    sys.exit(main())
