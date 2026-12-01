# Art Direction Brief & Craft Rules

Use this reference when you need exact structural formulas, bilingual EN/ZH writing standards, optical/material vocabulary, typography rules, or wallpaper composition ratios.

---

## 1. Anatomy of a 3-Paragraph Art Direction Brief

Modern natural-language text-to-image models parse spatial relationships, surface physics, and lighting far more accurately from coherent prose than from comma-separated tags.

### Paragraph 1 — Medium, Aspect, Camera & Hero Action (35–40% of length)
- Open immediately with the **aspect ratio + visual format** (e.g., `Vertical 4:5 high-key editorial beauty photograph...` or `16:9 宽屏史诗级自然风光桌面壁纸摄影...`).
- Anchor the **single dominant subject**, exact posture or motion, and immediate spatial environment.
- Establish the **camera angle & focal feel** (`eye-level 85mm portrait lens`, `low-angle wide architectural perspective`, `45-degree tabletop macro`, `strict orthographic front/side/back projection`).

### Paragraph 2 — Physical Materiality, Micro-Craft & Typography (35–40% of length)
- Describe **3–5 concrete physical textures** that sell realism or tactile craft:
  - *Ceramics & Stone*: hand-thrown speckled stoneware, crazed celadon glaze, honed pale limestone, raw carved pine.
  - *Glass & Liquids*: hand-blown ribbed borosilicate glass, prismatic caustic light patterns, cold condensation micro-droplets, suspended honey ribbon.
  - *Textiles & Paper*: unbleached raw linen, dense matte weatherproof nylon with heat-sealed seams, thick deckled cotton rag, crisp matte uncoated poster stock.
  - *Metals & Plastics*: bead-blasted anodized titanium, frosted translucent polycarbonate, burnished copper, matte satin-enamel casing.
- Specify **spatial depth** (clean foreground anchor, crisp midground hero, softly separated background).
- If the image contains **printed text, UI headers, signage, or comic speech bubbles**, put the exact short literal text inside quotes (`"SOLARIS DRIFT"`, `「二十四节气物候图鉴」`) and state its typographic style, placement, and contrast against the surface.

### Paragraph 3 — Lighting Physics, Color Discipline & Clean Finish (20–25% of length)
- Define the **exact light source and direction** (`crisp morning sunlight streaming through tall east-facing windows`, `high-altitude golden alpenglow grazing the summit ridge`, `diffused softbox key light with clean specular highlights`).
- Constrain the **color palette to 2–3 dominant hues + 1 accent** to prevent muddy rainbow noise.
- End with **clean optical rendering quality** (`digital medium-format optical clarity`, `razor-sharp cel linework`, `museum print fidelity`) and **one concise exclusion sentence** (`Omit watermarks, extra clutter, and artificial grain.`).

---

## 2. Bilingual Length & Style Discipline

| Language | Target Range | Sweet Spot | Style Notes |
| :--- | :--- | :--- | :--- |
| **English (`en`)** | 135–195 words | ~155 words | Vivid concrete nouns and active verbs; 2–3 tight paragraphs; avoid repetitive filler adjectives. |
| **Chinese (`zh`)** | 195–275 CJK chars (215–305 non-space chars) | ~240 CJK chars | Idiomatic Chinese visual-direction prose (`清澈上午日光`, `温润青瓷`, `利落留白`); NEVER translate English clauses word-for-word. |

**Rule on Mixed-Language Prompts**:
- Write the entire brief in one consistent language (`en` OR `zh`).
- Exception: When an English poster, storefront, or UI intentionally displays short Chinese signage (or a Chinese design sheet intentionally includes a crisp English subtitle like `PBR MATERIAL CALLOUT SHEET`), quote only that literal on-image text.

---

## 3. Typography & On-Image Text Rules

Modern natural-language generators render crisp typography when constrained properly:
1. **Short & Punchy**: Keep display headlines to **2–5 English words** or **2–8 Chinese characters** so they stay legible at ~250px thumbnail width.
2. **Exact Literal Quotes**: Always wrap exact strings in `"..."` (English) or `《...》` / `「...」` (Chinese). Never write vague instructions like *"with some stylish title text"*.
3. **Physical Integration**: Specify *how* the text lives on the surface (foil-stamped onto cream cotton card, embossed on frosted glass, screen-printed onto matte paper, bent optically behind a curved acrylic lens, cleanly aligned in a studio header bar).
4. **Fictional Brands Only**: Invent tasteful original brand or studio names (`SOLO`, `RIVERMERE`, `云岫青书`, `清川茶事`)—never real trademarks.

---

## 4. Composition & Aspect Ratio Playbook

| Aspect Ratio | Best Use Cases | Spatial Rule |
| :--- | :--- | :--- |
| **`9:16`** | Phone lock-screen wallpapers, vertical webtoons, short-drama key frames | For wallpapers, keep the **top 25–35% uncluttered** (sky, soft cloud gradient, water reflection) for lock-screen clock legibility. Anchor the subject in the lower-middle third. |
| **`16:9`** | Desktop wallpapers, widescreen cinema stills, gameplay HUD screenshots, game production sheets | For wallpapers, place hero mass on the left or right rule-of-thirds line with vast breathing scenery opposite. For studio sheets, divide cleanly into 2–4 structured zones. |
| **`4:5` / `3:4`** | Social/Explore feeds, e-commerce hero ads, posters, editorial magazines, infographics, solo portraits | Strong central or diagonal hero silhouette filling 55–70% of frame with generous clean margins. |
| **`2:3`** | Vertical documentary portraits, classical print posters, tall architectural framing | Use vertical architectural lines, doorways, or natural frames to pull the eye directly to the focal subject. |
| **`3:2` / `4:3`** | Wildlife telephoto shots, gourmet food spreads, architectural cutaways, historical cinema | Balanced horizontal storytelling with clear foreground-to-background progression. |
| **`1:1`** | Sculptural still life, glass fruits, knolling flat-lays, tabletop lifestyle, brand iconography | Disciplined geometry, even outer margin, zero awkward edge cropping. |

---

## 5. Model Compatibility Notes (v1.0)

- **Primary Target**: Prose-driven high-resolution text-to-image models (**GPT Image 2.6** and peers with strong natural-language, layout, typography, and multi-panel comprehension).
- **Naturally Compatible With**: Flux (Dev/Pro/Kontext), Seedream, Imagen 3/4, Recraft V3, Ideogram 3 — all benefit from clear 3-paragraph physical descriptions and exact quoted typography.
- **Not for Flag-Syntax Engines**: Do **not** append `--ar`, `--v`, `--s`, `--stylize`, or `(weight:1.3)` syntax in this skill's default natural-language mode. If a user explicitly requests Midjourney or Stable Diffusion tag syntax, adapt the visual concepts separately rather than mixing parameter flags into prose briefs.
