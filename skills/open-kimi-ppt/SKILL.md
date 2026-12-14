---
name: open-kimi-ppt
description: Create, edit, replicate, read, and export presentations, PowerPoint/PPT/PPTX decks, posters, and infographics as editable PPTD projects plus offline PPTX (fade) and PDF. Uses a planning-first workflow, design-system presets, runnable themes, lint, and rendered QA.
---

# Open Kimi PPT — Agent Spec

`<skill_dir>` = the directory containing this `SKILL.md` (e.g. `~/.agents/skills/open-kimi-ppt` or `~/.claude/skills/open-kimi-ppt`).  
**Default output**: a self-contained `<deck_dir>/` containing an editable PPTD project, offline `deck.pptx` (fade transitions), and `deck.pdf` (full deliverable manifest in §7).

---

## 1. Execution Directive & Rapid Requirement Alignment

### Step 1A — Instant Intake Classification
Before outlining, researching deeply, or writing any slide, classify the request along four axes:
1. **Purpose**: `create` (new deck from topic/doc/outline or `.pptx` template) | `edit` (local changes or polish to existing `.pptx`/PPTD) | `replicate` (1:1 from images/PDF) | `poster` (infographic / poster / single visual).
2. **Design Direction**: `preset:<id>` (named preset under `reference/design_system/`) | `pptx-template:<file>` (user-supplied `.pptx`) | `style-transfer:<ref>` (URL / screenshot / reference deck) | `self-directed` (no or light style constraints).
3. **Input Depth**: `bare topic` | `document/URL` | `outline/script` (if given a document or outline without prohibiting expansion, search to enrich with relevant facts and cases).
4. **Delivery Parameters**: `audience`, `goal`, `delivery mode` (`live | reading | hybrid`), `page budget` (user count > outline > doc estimate > alignment recommendation), and `language`.

### Step 1B — Alignment Gate (0 or 1 Round, ≤ 3 Questions)
Never stall in multi-round back-and-forth, and never output slides blindly on an underspecified request:
- **Fast-path skip (`0` questions)**: Skip when given a full document, page-by-page outline/script, `.pptx` template with clear scope, fixed parameters (`audience`, `goal`, `length`), or a "don't ask" instruction. If scope is fixed without a named style, default to `self-directed` (`frame: region`). Record inferred defaults in `brief.assumptions` and proceed.
- **Rapid 1-round alignment (`≤ 3` optioned questions with grounded defaults)**: Run ONLY when parameters are underspecified, ambiguous, or conflicting (`"10"` vs `"30+"` pages, incompatible preset + style, missing files/URLs, or undetermined purpose/delivery mode/direction when scope is not fixed):
  - **`Create` (bare/public topic)**: Run 3–6 quick searches first **when external/public and search is available** (else ground in prompt/local files). Ask once covering: (1) **Audience + goal**, (2) **Scope / emphasis**, (3) **Length + delivery mode (`live | reading | hybrid`) + visual direction** (`開放式版面 (frame: region)` vs `卡片式 / runnable template` in §3.2 or a `design_system` preset — fold into slot 3 or replace an answered slot so total `≤ 3`).
  - **`Edit` / `Replicate` / `Poster` (underspecified)**: Ask once covering `(1) target scope / pages`, `(2) asset / style / canvas constraints`, `(3) output format / delivery mode`.
  - **Delivery & fallback**: Use the host agent's clarification tool when available; otherwise output the same `≤ 3` optioned questions with defaults in plain text and wait once.

### Step 1C — Continuous Execution, Lazy-Loading & Parallelism
- **Run end-to-end once aligned**: Never pause mid-workflow unless the user requested an outline/wireframe review.
- **Lazy-load only**: Never pre-read all of `reference/` or the ~1,870-line `scripts/pptd_kit.py`. Load only triggered §3–§4 references; inspect kit helpers via `python <skill_dir>/scripts/pptd_kit.py [filter]` (signatures, 1-line docs, `THEMES`, `LAYOUTS`, `SEMANTIC_ICONS`).
- **Parallelize & version**: Batch media fetches into `media/`, write multiple `.page` files per turn, run independent commands concurrently, and put new full iterations in sibling folders.

---

## 2. Environment & Hard Invariants

- **Runtime & dependencies**:
  - **Python 3.9+** required (ask user to install if missing; on Windows enable *"Add python.exe to PATH"*).
  - `scripts/icons.py search` and `scripts/svgpath.py` use **pure Python stdlib** (`icons.py shape` CLI lazy-imports `PyYAML`). `scripts/storyboard.py`, `scripts/lint_pptd.py`, and `scripts/pptd_kit.py` require `PyYAML` upfront (plus `Pillow` for `Page.annotated_image`, glass `wallpaper`, and `Kit.rounded`).
  - `scripts/pptd2pptx.py` (`PyYAML`, `lxml`, `python-pptx`, `Pillow`) and `scripts/render_pptx.py` (`Pillow`, plus `PyMuPDF` for LibreOffice) attempt `pip install --user` when missing; on PEP 668 / `uv` Pythons, run inside a virtualenv or `uv` environment.
  - **Renderer (strongly recommended)**: Microsoft PowerPoint (Windows COM) or LibreOffice (`soffice`). If neither is available, run multi-round structural QA and disclose that visual QA was skipped.
  - **Optional**: Node.js 18+, Chromium, and network access (for `node <repo_dir>/bin/open-kimi-ppt-skill.js serve` in this offline fork's repo checkout — upstream npm uses `npx open-kimi-ppt-skill serve` — or `scripts/export_images.py`). Never block delivery on them.
- **Precedence**: `User request > Design system > Scenario guide > Decoration defaults`. Never mix styles or auto-pick a preset without user agreement.
- **Frame default**: `frame: region` (open bento layout, no cards). Use `frame: card` ONLY when the chosen design system uses cards or the user explicitly chooses card layout.
- **Zero evidence fabrication**: Every slide metric/claim traces to a `plan/facts.md` ID (with unit, period/year, and scope). Label estimates `推估`, missing values `〔待填〕`, low-confidence facts with `caveat`, and preserve conflicting sources side-by-side.
- **Font floor**: Default `18px` (`24px` for large rooms). Fix overflow, nowrap clipping, or orphan last lines by cutting copy, splitting `<p>`, or adjusting layout — **never shrink below the font floor**.
- **Vector icons only**: Never emit Font Awesome `icon` elements (skipped by `pptd2pptx.py`). Use `scripts/icons.py` (`page.icon` / `page.svg` / `icons.py shape`), custom `<svg>` shapes, or OOXML preset shapes (`reference/shapes.md`).
- **Computed cross-references & consistent reveals**: Never hardcode page numbers (e.g., `P12`); compute via `Storyboard.page_numbers()`. Place quiz answers and staged reveals in `p.takeaway(text, reveal=...)` (storyboard `reveal:`) so they stay anchored in one place.
- **Offline converter only**: Always export PPTX via `scripts/pptd2pptx.py` (never legacy `scripts/export_pptx.py` unless the user confirms Kimi restored it; never obtain, patch, recompile, or bypass Kimi WASM/signing). Chart conversion supports **`bar`/`column` (clustered/stacked) and `pie`/`doughnut` only** (other `reference/pptd.md` §5 chart types fall back to bar/column); skips `element animations`, `groups`, `SmartArt`, and `audio/video`. **Extend `pptd2pptx.py` generally — never deck-specifically.**
- **Copy & language**: Use concrete claim titles (not topic labels) on body pages; gloss technical terms once (e.g. `非期望產出（碳排）`); no trailing `。` on slide copy; no rhetorical questions in body copy; no AI clichés (`"not X, but Y"`, `"X is Y"`, `"why / how"`, `"key takeaway"`, `"closed loop"`, `"N battlefronts"`). Language priority: `user explicit > source material > conversation language`.

---

## 3. Template & Design-System Invocation & Comprehension Protocol

**Explicit prohibition**: **Never invent slides directly from memory or bypass the repository's design systems, runnable templates, or scenario guides.** Before running storyboard layout (`--stage layout`), writing `build.py`, or authoring `.page` files, execute the matching path below and record `design`, `scenario`, `frame`, `decor`, and `colors` in `plan/storyboard.yaml`.

1. **Named Preset (`preset:<id>`)**:
   - Glob `<skill_dir>/reference/design_system/*/<id>/design.md` and read it **in full**.
   - Presets use **`PART A` (Baseline) + `PART B` (Signature System)** where `PART B` overrides `PART A`, **numbered sections (`## 1. Style Positioning` … `## 11.`, or `## 1. Visual DNA …`)**, or **unnumbered topic `##` sections**.
   - Follow `design.md` over generic scenario defaults (`slides_categories/`), and never mix preset rules.

2. **Runnable Briefing Templates (`bright-blue-bento-briefing`, `ink-ivory-briefing`, `sage-mist-briefing`, `ios-glass-briefing`, `clear-briefing`)**:
   - Located under `<skill_dir>/reference/design_system/academic/<id>/`; `Kit(..., theme=...)` keys: `"bright-blue"`, `"ink-ivory"`, `"sage-mist"`, `"ios-glass"`, `"clear"`.
   - Read **`design.md` AND `sample_build.py`** (plus **`preview.jpg`** when vision is available) before building:
     - *Explicit-coordinate idiom* (`bright-blue-bento-briefing/sample_build.py`): explicit-coordinate primitives (`p.card`, `p.stat`, `p.ring`, `p.bar`, `p.segments`, `p.chart` on `316+556` / `436+436`); does **not** call `Page.cover` or `Page.modules`.
     - *Module-driven idiom* (`ink-ivory-briefing/sample_build.py`, invoked via `runpy` by `sage-mist`, `ios-glass`, `clear`): `Page.cover` + `Page.header` + `Page.modules(page, frame="card")` + `Page.takeaway` + `Page.footer`.
     - `Page.breather`, `Page.closing`, `kind: hero`, and `hero: true` are defined in `scripts/pptd_kit.py` and `design.md`/`storyboard.md` (not `sample_build.py`).
   - **Never copy `sample_build.py`'s fictional 20-bus-route copy, titles, numbers, or topic media** — adapt only the code idiom (`ink-ivory-briefing/cover.jpg` abstract waves may be reused when fitting).

3. **User-Supplied `.pptx` Template (`pptx-template:<file>`)**:
   - `scripts/` has **no `pptx2pptd.py`** converter, and `render_pptx.py` does **not** install `python-pptx`.
   - Before generating, render slides into a writable working folder (`python <skill_dir>/scripts/render_pptx.py <input>.pptx --output <work_dir>/.qa-images --cols 2`, never polluting a read-only source folder) AND inspect its XML/styles/media via `python-pptx` — or Python stdlib `zipfile` + `xml.etree.ElementTree` if `python-pptx` is missing — to extract palette, fonts, margins, cover/divider/closing skeletons, and reusable assets.
   - Translate those extracted tokens and page skeletons into PPTD (`reference/pptd.md` §1–§5) or a matching `Kit` / `build.py` configuration.

4. **Style Transfer (`style-transfer:<ref>`)**:
   - Inspect the **actual visuals** (rendered screenshots, reference images, or live page visuals — never text alone) to extract palette roles, type hierarchy, layout skeleton, surface material, and component language, reusing source fonts/illustrations/proportions where permitted.

5. **Self-Directed (`self-directed`)**:
   - Read `<skill_dir>/reference/slides_categories.md` and the matched `<skill_dir>/reference/slides_categories/<scenario>.md` **first**.
   - You may *propose* a fitting preset or runnable template during Step 1B alignment, applying it only upon user agreement; otherwise follow the scenario guide + `frame: region` + `reference/decoration.md` block vocabulary.

---

## 4. On-Demand Reference Router

Read only the references triggered by the current task (all paths relative to `<skill_dir>` unless noted):

| Trigger | Read |
|---|---|
| New deck workflow, stage gates, QA order, feedback fixes | `reference/design-workflow.md` |
| Storyboard YAML schema, 12×6 bento layouts, module kinds | `reference/storyboard.md` |
| Visual-led reading decks, evidence annotation (`Page.annotated_image`, `free_spot`), flows, scenario comparisons | `reference/visual-patterns.md`, `reference/examples/visual_patterns.py` |
| Styling, card craft (§6), polish (§9), material (§10–11), main vs. supporting & scatter charts (§12) | `reference/decoration.md` |
| Scenario rules or preset selection | `reference/slides_categories.md` → `reference/slides_categories/<id>.md` |
| Named preset or runnable briefing template | See §3.1–§3.2 (`design.md`, plus `sample_build.py` and `preview.jpg` for runnable templates) |
| Hand-written / converted `.page` editing or unsupported kit elements | `reference/pptd.md` (§1–§5; §6 animations only if needed), `reference/shapes.md` |
| Vector icons, fonts, or posters / single visuals | `reference/icons.md`, `reference/fonts.md`, `reference/general-poster.md` |
| Kit API signatures, `THEMES`, `LAYOUTS`, `SEMANTIC_ICONS` | `pptd_kit.py [filter]` (see Step 1C; do not read full source upfront) |
| Illustrated preset catalog (repo checkout only) | `theme.md` / `theme_EN.md` in repository root (not inside installed `<skill_dir>`) |

---

## 5. Mode Routing

### Create (New Deck)
1. **Plan → Gate 1 (`outline`)**: Build `plan/facts.md` (`F1, F2...` with unit/period/scope/confidence), compare 2–3 storylines (SCR default for analysis/decision/proposal), and write pyramid outline in `plan/storyboard.yaml` (`governing_claim` → part `claim`s → claim `title`s → `takeaway` ≤ 40 CJK chars). Verify:
   ```sh
   python <skill_dir>/scripts/storyboard.py check <deck>/plan/storyboard.yaml --stage outline
   ```
2. **Layout → Gate 2 (`layout` + wireframe)**: Complete §3 template/design-system comprehension, then populate bento `layout`, `modules` (real draft copy/data), `brief.decor`, `brief.colors`, and 1 visual anchor per page. Check and visually inspect grayscale wireframe before styling:
   ```sh
   python <skill_dir>/scripts/storyboard.py check <deck>/plan/storyboard.yaml --stage layout
   python <skill_dir>/scripts/storyboard.py wireframe <deck>/plan/storyboard.yaml --out <deck>/plan/wireframe --force
   python <skill_dir>/scripts/pptd2pptx.py <deck>/plan/wireframe/wireframe.pptd --force
   python <skill_dir>/scripts/render_pptx.py <deck>/plan/wireframe/wireframe.pptx --cols 3
   ```
3. **Build**:
   - **Decks > 5 pages**: Write reproducible `<deck>/build.py` on `scripts/pptd_kit.py` driven by `plan/storyboard.yaml` (inspect APIs via Step 1C; adapt §3.2 `sample_build.py` idioms when using a theme).
   - **Decks ≤ 5 pages**: Either `build.py` on `pptd_kit.py`, or hand-written `.page` files strictly following `reference/pptd.md` §1–§5.
   - **Media & icons**: Body pages need real visual evidence (photos, interfaces, charts, diagrams — never text + color blocks alone). Source order: `user assets → official/credible → search → generated`; batch into `media/`, crop/frame to fit (never stretch). Icons: `python <skill_dir>/scripts/icons.py search <english words>` or custom SVG (`reference/icons.md`).
   - **Speaker notes (`page.notes`)**: Required for `live`/`hybrid` decks or when asked (one concise paragraph/page with key numbers → PowerPoint notes pane); omit for `reading` unless asked.
   - **Element animations (`.page` YAML `animations:` per `reference/pptd.md` §6 — not a `pptd_kit.Page` attr)**: Only on request or `live` decks needing staged disclosure (1–3 groups: `fade-in`, `fly-in`, `zoom-in`; none for `reading`/print). **Not exported to PPTX** — disclose if used.

### Edit / Replicate / Poster
- **Edit**:
  - **Existing PPTD project**: Read `deck.pptd` and edit `pages/*.page` (or `build.py`) directly; skip `.pptx` extraction and storyboard unless adding/reordering pages.
  - **Existing `.pptx` file**: Inspect via §3.3 (`render_pptx.py ... --cols 2` + `python-pptx` or `zipfile`/XML extraction) into editable PPTD (`reference/pptd.md` §1–§5). Verify converted pages, then edit ONLY the requested scope (diff against rendered original if layout drifts). Skip storyboard unless adding or reordering pages.
- **Replicate**: Measure 1:1 from source images/PDF (use grid lines/close-ups) using native PPTD shapes, `icons.py`/custom SVG, and cropped source photos. Skip storyboard.
- **Poster / Infographic**: Read `reference/general-poster.md`; build a 1–few page editable PPTD project first, then validate, convert, and render.

---

## 6. Mandatory Verification Gates (Gates 3–5)

Do not deliver until Gates 3–5 pass. Fix root causes in `plan/storyboard.yaml`, `build.py`, or `.page` files and repeat Gates 3–4 until clean.

- **Gate 3 — Static Lint** (0 errors, resolve all plausible warnings; note estimates are conservative — confirm on rendered images):
  ```sh
  python <skill_dir>/scripts/lint_pptd.py /abs/deck/deck.pptd --min-font 18 --strict
  ```
- **Gate 4 — Convert & Rendered Visual QA** (mandatory when vision is available):
  ```sh
  python <skill_dir>/scripts/pptd2pptx.py /abs/deck/deck.pptd --force
  python <skill_dir>/scripts/render_pptx.py /abs/deck/deck.pptx --cols 2   # use --pages 2,3,8 while iterating
  ```
  *(Flags: `--lang auto|zh-TW|zh-CN|ja|ko` sets `FONT_MAP`/`EA_FONTS`; `--transition none` drops fade; dir arg works for single `.pptd`. Extend `pptd2pptx.py` generally, never deck-specifically.)*  
  Inspect `.qa-images/overview-<k>.jpg` (6 slides/sheet for > 8 slides) or `.qa-images/overview.jpg`, then verify every suspect slide at full resolution in `.qa-images/pages/<n>.png`. Fix in strict priority order:
  1. Data accuracy, completeness, and evidence traceability (`facts.md` IDs, units, periods, caveats);
  2. Canvas bounds, container overflow, and clipped text/legends;
  3. Text/element overlaps and collisions;
  4. Image sharpness, aspect ratio (no stretching), and no text over faces/products/logos;
  5. Claim titles, one-clause takeaways, and consistent reveals;
  6. Hierarchy, WCAG contrast, orphan lines / line-initial punctuation, alignment, and type scale;
  7. Chart readability (ticks, labelled average lines, corner quadrant labels, merged coinciding points, `free_spot` labels, broken reference lines behind labels, out-of-range notes);
  8. Visual anchor, material coherence, concentric corners, and tonal polish (`reference/decoration.md` §6, §9–§12).
- **Gate 5 — Final Package & Cleanup** (run once Gate 4 passes):
  ```sh
  python <skill_dir>/scripts/render_pptx.py /abs/deck/deck.pptx --embed-fonts --pdf-to /abs/deck/deck.pdf
  ```
  Verify `deck.pptx` + `deck.pdf` exist and check `"fonts_embedded"` in the JSON summary (`false` under LibreOffice; `true` under PowerPoint). Then delete `.qa-images/` and `plan/wireframe/`.

---

## 7. Definition of Done

Deliver a self-contained project directory (`deck.pptd`, `pages/*.page`, `media/*`, `deck.pptx`, `deck.pdf`, plus `build.py` and `plan/{facts.md, storyboard.yaml}` when generated). Skip `.pptx` only on an explicit PPTD-only request or a verified environment blocker (disclose blocker and still deliver the PPTD project).

Final response MUST include:
1. **Clickable absolute local links**: `<deck_dir>/`, `deck.pptd`, `pages/`, `media/`, `deck.pptx`, `deck.pdf`, and `plan/{facts.md, storyboard.yaml}` when created.
2. **Required disclosures**: `brief.assumptions` (inferred defaults), `〔待填〕` placeholders, `推估` estimates, visual QA & `fonts_embedded` status (or if visual QA was skipped due to missing renderer/vision), and any offline PPTX converter limits hit (only `bar`/`column` and `pie`/`doughnut` charts; `element animations`, `groups`, `SmartArt`, `audio/video` are skipped; `export_images.py` is optional online-only).
3. **One optional next step**: edit `build.py` or `pages/*.page` and re-run lint → convert → render, or launch the local browser editor (`node <repo_dir>/bin/open-kimi-ppt-skill.js serve` from this offline fork's repo checkout, or `npx open-kimi-ppt-skill serve` for the upstream npm package → `http://127.0.0.1:55173/`, using Chromium for write access; folder upload is read-only).
