# image-prompt-craft

An open-source [Agent Skill](https://agentskills.io/home) for crafting **museum-grade, agency-grade, and studio-grade prompts** for modern natural-language text-to-image models (such as **GPT Image 2.6**, **Flux**, **Imagen**, and **Seedream**).

Distilled from **1,050+ real 2K generations** across commercial advertising, brand VI, photography, historical cinema, AAA game production sheets, global comic styles, clean anime wallpapers, and viral creative formats—achieving a **99.8% first-pass moderation acceptance rate** and dramatic reductions in digital noise, stiff facial expressions, and palette homogenization.

---

## Why This Skill Exists

Most generic image-prompt guides recycle outdated comma-separated tag soup (`masterpiece, 8k, hyperrealistic, film grain...`). On modern prose-driven generators, those habits actually **hurt** image quality:
- **Analog grain triggers** (`35mm film`, `film grain`, `Portra`) inject heavy muddy noise into clean digital portraits.
- **Multi-person smile prompts** produce uncanny stock-photo grins, whereas **solo craft-focused poses** look genuinely cinematic.
- **Unconstrained batch generation** rapidly drifts toward dark backgrounds and overused crutch words (`dark`, `amber`, `obsidian`, `travertine`).
- **Missing safety hygiene** causes avoidable moderation rejections on innocent creative concepts.

`image-prompt-craft` turns those empirical lessons into a **progressive-disclosure Agent Skill** complete with domain playbooks, verified bilingual golden examples, and zero-dependency Python linting scripts.

---

## Skill Structure

Follows the open [`agentskills.io`](https://agentskills.io/home) specification:

```text
image-prompt-craft/
├── SKILL.md                                    # Core Visual Director workflow & progressive router (<160 lines)
├── references/
│   ├── craft-rules.md                          # 3-paragraph Art Direction Brief, EN/ZH sizing, typography & aspect rules
│   ├── anti-patterns-and-safety.md             # Empirical failure fixes, noise traps, crutch-word table & moderation safety
│   ├── batch-production.md                     # Multi-pillar batch planning, sharding & visual QA loop
│   └── playbooks/
│       ├── commercial-and-branding.md          # E-commerce, beauty/food/3C, brand VI storefronts, knolling & magazines
│       ├── cinema-photo-and-history.md         # Wallpapers, clean solo humanist portraits, global historical cinema
│       ├── games-comics-and-anime.md           # Game promo KV, HUD screenshots, AAA sheets (PBR/Spine/VFX), global comics, clean cel anime
│       └── creative-and-tactile-art.md         # Miniatures-in-objects, cutaways, inflatable architecture, glass fruits, infographics & kinetic type
├── scripts/
│   ├── lint_prompts.py                         # Zero-dependency prompt linter (EN/ZH length, buzzwords, noise traps, safety, batch drift)
│   ├── validate_catalog.py                     # Batch catalog schema, file-integrity & cross-batch title dedup validator
│   └── make_contact_sheet.py                   # Optional Pillow script to stitch 5×5 labeled contact sheets for visual QA
└── assets/
    ├── golden-examples.md                      # 16 verified S+ bilingual (EN & ZH) prompts with craft notes
    ├── catalog-template.json                   # Batch catalog manifest template
    └── slot-blueprint-template.json            # Batch slot-planning blueprint template
```

---

## Installation

Copy or clone `image-prompt-craft` into your agent's skills directory (for example, `.agents/skills/image-prompt-craft` or your agent's global skills folder). Any Agent Skills–compatible assistant will automatically discover `SKILL.md` and load deeper references or scripts on demand.

---

## Quick Usage

### 1. With an AI Agent
- **Single prompt**: *"Use image-prompt-craft to write a 3:4 high-key beauty serum campaign prompt with crisp typography."*
- **Fix a bad prompt**: *"Upgrade this portrait prompt to remove digital grain and awkward posed smiles."*
- **Batch Explore feed**: *"Plan and generate 50 diverse bilingual prompts across game HUDs, architectural cutaways, and clean solo portraits, then lint and validate the catalog."*

### 2. Standalone CLI Scripts (Python 3.9+, stdlib only)

```bash
# Lint an inline prompt
python3 scripts/lint_prompts.py --text "Vertical 4:5 high-key editorial photograph..." --strict

# Lint a folder or batch catalog (includes anti-overfitting crutch-word drift check)
python3 scripts/lint_prompts.py path/to/catalog.json --strict

# Validate a batch catalog manifest & check cross-batch title uniqueness
python3 scripts/validate_catalog.py path/to/catalog.json --existing-catalogs prev/catalog.json

# Stitch generated images into 5x5 contact sheets for rapid visual review (requires Pillow)
python3 scripts/make_contact_sheet.py path/to/generated_images path/to/sheets --catalog path/to/catalog.json
```

---

## Roadmap
- **v1.0 (Current)**: Prose-driven natural-language text-to-image workflow, 4 domain playbooks, EN/ZH bilingual craft rules, deterministic linters, and 16 verified golden examples.
- **v1.1 (Planned)**: Modular `references/model-adapters/` (starting with an empirically verified Midjourney V8.2 / Niji 8 parameter-matrix adapter).

---

## License

[MIT](LICENSE)
