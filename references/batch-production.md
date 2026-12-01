# Batch Prompt Library & Cold-Start Production Guide

Read this reference **only** when producing a batch of **10 to 300+ prompts** (e.g., Explore feed cold-start, multi-style benchmark, design inspiration bank).

---

## 1. Batch Architecture: Pillars → Tracks → Slots

Never prompt an agent with *"generate 100 diverse image prompts"* in one shot—LLMs will repeat subjects, lighting, and clichés after item ~15. Use a strict **3-tier hierarchy**:

1. **Pillars (3–5 broad user-value themes)**: e.g., Commercial & Branding, Cinema & Photography, Games & Comics, Viral Creative Concepts.
2. **Tracks (10–18 concrete visual formats)**: Each track owns a distinct visual medium and silhouette (e.g., `game-gameplay-hud`, `creative-cutaway-cross-section`, `photo-clean-solo-humanist`). Cap any single track at **8–15% of the batch**.
3. **Slot Blueprint (`slots.json`)**: Pre-assign every item's `id`, `track`, `language`, `aspect_ratio`, `lighting_key`, and a unique 1-line `concept_seed` **before** writing prose. See `assets/slot-blueprint-template.json`.

---

## 2. Quantitative Balance Targets (Explore Waterfall Proven)

| Dimension | Recommended Distribution | Why It Works |
| :--- | :--- | :--- |
| **Aspect Ratios** | **50–55% Vertical** (`4:5`, `3:4`, `2:3`, `9:16`) · **35–40% Horizontal** (`16:9`, `3:2`, `4:3`) · **8–12% Square** (`1:1`) | Vertical cards create strong waterfall rhythm; horizontal cards break monotony and showcase widescreen cinema/HUD/sheets. |
| **Lighting Key** | **70–78% High-Key / Bright Daylight** · **22–30% Warm Golden or Dramatic** | Prevents dark-feed fatigue while letting dramatic golden/emerald/moonlit pieces pop cleanly. |
| **Language Mix** | Match audience (e.g., 100% EN, 100% ZH, or **55% EN / 45% ZH** bilingual) | Native Chinese tracks excel at Oriental aesthetics, dynasties, tea/porcelain craft, and Chinese editorial typography; English excels at global cinema, Swiss/kinetic type, and AAA Western sheets. |
| **Subject Diversity** | **Zero duplicate hero motifs** within or across batches | Pre-plan every `concept_seed` in the slot blueprint so two writers never both invent "coffee shop storefront" or "alpine train". |

---

## 3. Parallel Sharding Workflow (For 50–300+ Prompts)

When scaling past 30 prompts, split the slot blueprint into **shards of 25–50 slots**:
1. **Plan First**: Generate the full `slots.json` upfront and verify zero overlapping concepts, balanced ratios, and balanced lighting keys.
2. **Write in Shards**: Assign each shard its filtered slice of `slots.json` + the core craft & safety rules. Require each shard to output:
   - Plain-text prompt files (`prompts/001.md`, `002.md`, ...) with zero markdown formatting.
   - A shard manifest JSON matching `assets/catalog-template.json`.
3. **Merge & Audit**: Merge all shard manifests into `catalog.json`, then run both deterministic verification scripts:

```bash
python3 scripts/validate_catalog.py path/to/catalog.json --base-dir path/to/batch_dir
python3 scripts/lint_prompts.py path/to/catalog.json --base-dir path/to/batch_dir --strict
```

If appending to an existing multi-batch library, pass `--existing-catalogs prev1/catalog.json prev2/catalog.json` to `validate_catalog.py` to catch cross-batch title collisions automatically.

---

## 4. Post-Generation Visual QA Loop

Prompt quality is only half the cycle—always close the loop with real generated images:
1. Check the API run's `summary.json` for any `moderation_blocked` or failed items; rewrite and retry immediately while logging the trigger phrase.
2. Generate labeled **5×5 contact sheets** for rapid visual scanning:
   ```bash
   python3 scripts/make_contact_sheet.py path/to/generated_images path/to/sheets --catalog path/to/catalog.json
   ```
3. Audit every contact sheet for **4 failure patterns**:
   - *Unexpected digital noise/grain* → hunt for hidden analog/film/sparkle keywords.
   - *Stiff facial expressions* → convert multi-person posed smiles into solo craft-focused candid frames.
   - *Palette convergence* → inspect crutch-word counts via `lint_prompts.py` and raise high-key quota on the next batch.
   - *Weak 250px thumbnail pop* → simplify cluttered multi-subject scenes into one bold dominant silhouette.
