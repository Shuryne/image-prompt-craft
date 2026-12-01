---
name: image-prompt-craft
description: Craft high-magnetism, production-grade prompts for modern natural-language text-to-image models (such as GPT Image 2.6, Flux, and similar prose-driven generators). Use when writing a single art-directed image prompt, upgrading a weak or noisy prompt, fixing moderation blocks, or building a diverse multi-category prompt library for an Explore feed or creative catalog.
license: MIT
compatibility: Works with any Agent Skills-compatible AI agent. Optional linting and catalog validation scripts require Python 3.9+ (standard library only); optional contact-sheet generation requires Pillow.
metadata:
  version: "1.0.0"
  category: visual-generation
  languages: "en, zh"
---

# Image Prompt Craft — Visual Director Skill

Turn vague visual ideas into museum-grade, agency-grade, or studio-grade prompts for **modern natural-language text-to-image models**. Every principle in this skill was empirically distilled from **1,050+ high-resolution (2K) generations** achieving a **99.8% first-pass moderation pass rate** across commercial photography, branding, cinema, historical drama, AAA game production, global comics, clean anime, and viral creative formats.

> **Core Philosophy**: Modern text-to-image models respond best to a **tight Art Direction Brief**—clear physical materiality, disciplined optical physics, exact quoted typography, and strong figure-ground contrast—not comma-separated tag soup or hype buzzwords.

---

## 1. Choose the Operating Mode

Identify which mode the user needs before loading extra references:

- **Mode A — Single Prompt Craft or Rewrite** (default): The user wants 1–5 polished prompts, a remixable commercial concept, a wallpaper, a game/comic sheet, or a fix for a noisy/blocked prompt.
  - Follow the **5-Step Visual Director Workflow** below.
  - Load **at most one** domain playbook from `references/playbooks/` that matches the subject.
- **Mode B — Batch Library / Cold-Start Production**: The user wants 10–300+ prompts across multiple styles or categories (e.g., Explore feed cold-start, moodboard bank, benchmark suite).
  - Read `references/batch-production.md` **before** planning slots or writing prompts.
  - Always run `scripts/lint_prompts.py` and `scripts/validate_catalog.py` before delivering a batch.

---

## 2. The 5-Step Visual Director Workflow

### Step 1 — Pass the 0.3-Second Stop-Scroll Test
Before drafting a single sentence, lock in four visual properties so the image commands attention even as a ~250px feed thumbnail:
1. **Single Dominant Silhouette**: One unmistakable hero mass with strong tonal or chromatic figure-ground separation—never uniform visual confetti.
2. **Tangible Physical Craft**: Ground digital perfection with believable real-world textures (hand-thrown matte stoneware, crisp condensation droplets, bent acrylic refraction, deckled cotton rag, woven linen threads).
3. **Creative Hook & Remix Desire**: Give every commercial or editorial scene an imaginative angle so viewers immediately think *"How was this prompted? I want to remix it."*
4. **Clean Visual Breathing Room**: Avoid over-crowding every corner with sparkles, dust, floating particles, or unnecessary background extras.

### Step 2 — Lock Aspect Ratio & Spatial Intelligence
State the aspect ratio naturally in the opening sentence (never append legacy flags like `--ar` unless the user explicitly asks for a flag-driven engine):
- **`4:5` / `3:4` / `2:3` (Vertical Feed & Posters)**: Ideal for e-commerce hero shots, portraits, editorial posters, magazine covers, comic pages, and vertical infographics.
- **`9:16` (Phone Lock-Screen Wallpaper & Webtoon)**: For wallpapers, explicitly reserve the **upper 25–35%** as airy sky, clean gradient, or calm negative space so a lock-screen clock reads effortlessly.
- **`16:9` / `3:2` / `4:3` (Desktop Wallpaper, Cinema, Game HUD & Sheets)**: For desktop wallpapers, anchor the hero on the left or right rule-of-thirds vertical while keeping the opposite side open. For production sheets and cutaways, specify clear panel or callout hierarchy.
- **`1:1` (Still Life, Knolling, Brand Iconography)**: Center a sculpted object, balanced flat-lay, or radial diagram with crisp edge margins.

### Step 3 — Draft a 3-Paragraph Art Direction Brief
Write natural, evocative prose—never keyword lists, markdown bullets, or template brackets:
- **Paragraph 1 — Format, Aspect & Hero Action**: Open with medium, aspect ratio, camera framing, and the primary subject performing a specific, natural action in a concrete setting.
- **Paragraph 2 — Materiality, Composition & Literal Text**: Detail tactile surfaces, costume/product craftsmanship, foreground-midground-background layering, and any on-image typography in exact quotes (`"PURE GLOW"`, `「立春」`, max 2–6 words/characters per headline for razor-sharp legibility).
- **Paragraph 3 — Optics, Palette, Lighting & Clean Finish**: Specify natural/studio light direction, lens focal length & aperture feel, a disciplined **2–3 dominant hue palette**, clean digital optical clarity, and one brief closing exclusion sentence (e.g., `Omit watermarks, extra props, and artificial grain.`).

**Target Length Sweet Spot** (for optimal semantic density without model drift):
- **English (`en`)**: **135–195 words** across 2–3 paragraphs.
- **Chinese (`zh`)**: **195–275 CJK characters** (~215–305 non-whitespace characters) across 2–3 paragraphs of idiomatic Chinese art-direction prose (never stiff translationese).

### Step 4 — Enforce the Empirical Guardrails
Apply these non-negotiable rules on every run (read `references/anti-patterns-and-safety.md` for full rationale, replacements, and real failure cases):
1. **Zero AI Buzzwords**: Never write `masterpiece`, `8k`, `4k`, `hyperrealistic`, `photorealistic`, `ultra-detailed`, `trending on artstation`, `award-winning`, `stunning`, `breathtaking`, `intricate details`.
2. **Zero Noise/Grain Trigger Traps**: Avoid `film grain`, `35mm film`, `Kodak`, `Portra`, `analog grain`, `颗粒`, `噪点`, `胶片颗粒` unless the user explicitly asks for vintage lo-fi grain—modern generators often over-inject heavy digital noise when triggered. Use clean optical language (`digital medium-format optical clarity`, `clean fine-tonal gradation`).
3. **Natural Solo Expressions Over Multi-Person Grins**: Multi-person face-to-face smiling scenes often produce stiff stock grins. Favor **solo subjects absorbed in a genuine physical activity** (craft, reading, observing light) or natural candid profiles.
4. **Anti-Overfitting Lighting & Crutch-Word Discipline**: Do not default to dark/moody scenes or overused crutch tokens (`dark`, `amber`, `obsidian`, `travertine`, `charcoal`, `brushed brass`, `vermilion`, `terracotta`). Actively explore sunlit high-key spaces, glacier whites, sea-glass greens, buttercream, cobalt, limestone, sage, lilac, and honey-gold.
5. **Clean Anime & Game Clarity**: For anime wallpapers and game art, avoid high-frequency sparkle/stardust/glitter clutter and generic silver-haired lace-dress repetition. Use crisp cel shading, bold silhouettes, and clear atmospheric depth.
6. **Zero Trademark, Living Artist, or Moderation Triggers**: Never reference real brands, copyrighted IPs, living artists, or celebrities—describe the visual craft traits instead. Never use gore, weapons aimed at people, `plasma/rail-emitter` weapon sheets, nudity/sheer wet garments, or minors in moody/fashion/dramatic contexts; describe human subjects explicitly as clothed adults.

### Step 5 — Verify & Polish
- **Output format for saved `.md` prompt files**: Write **plain prose only**—no `#` titles, no `**bold**`, no code fences, no `[placeholder]` brackets, and no trailing metadata.
- **Automated linting**: When writing prompt files or batches, run `scripts/lint_prompts.py` to deterministically verify length, banned buzzwords, noise traps, trademark leakage, moderation triggers, and crutch-word frequency.

---

## 3. Progressive Disclosure Index

Load supporting files **only when the condition matches**:

| When you need... | Load or Run |
| :--- | :--- |
| Detailed 3-paragraph anatomy, EN/ZH length & typography rules, wallpaper spacing, optical/material vocabulary | `references/craft-rules.md` |
| Full ban lists, noise-trap & expression fixes, real moderation failure cases, brand/artist visual-trait replacements | `references/anti-patterns-and-safety.md` |
| E-commerce hero shots, beauty/food/3C exploded views, brand VI storefronts, knolling, posters & magazine covers | `references/playbooks/commercial-and-branding.md` |
| Nature/wildlife wallpapers, clean solo humanist portraits, global historical cinema, color scripts & costume sheets | `references/playbooks/cinema-photo-and-history.md` |
| Game promo KV posters, in-game HUD screenshots, AAA sheets (Turnaround/Spine/PBR/GSD/Blockout/VFX), global comics, clean cel anime & motion-comic first frames | `references/playbooks/games-comics-and-anime.md` |
| Miniatures-in-objects, cutaway cross-sections, inflatable architecture, glass gastronomy, science infographics, kinetic type & tactile crafts | `references/playbooks/creative-and-tactile-art.md` |
| Multi-pillar batch planning, aspect-ratio balance, high-key/moody quotas, slot blueprints & deduplication | `references/batch-production.md` |
| Proven S+ bilingual reference prompts with craft breakdowns | `assets/golden-examples.md` |
| Deterministic prompt quality & safety audit (single file, folder, or catalog) | `python3 scripts/lint_prompts.py <path>` |
| Batch catalog schema, file-existence, and title-uniqueness validation | `python3 scripts/validate_catalog.py <catalog.json>` |
| Visual QA contact sheets (5×5 labeled grids) after generating a batch | `python3 scripts/make_contact_sheet.py <images_dir> <out_dir>` |

---

## 4. Delivering Prompts to the User

- **Single prompt in chat**: Deliver the clean ready-to-paste prompt (in the user's requested language, or offer EN/ZH if unspecified), plus a 1-line note on recommended aspect ratio and key visual hook. Do not bury the prompt under long essays.
- **Prompt upgrade / debugging**: State in 2–3 crisp bullets *why* the original failed (e.g., noise trigger, cluttered composition, trademark/moderation risk), then deliver the rewritten prompt directly.
- **Batch generation**: Produce clean plain-text `.md` files + a validated `catalog.json` (see `assets/catalog-template.json`), run both validation scripts, and report pass counts, aspect distribution, and lighting balance.
