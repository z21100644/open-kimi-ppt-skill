# Deck design workflow

Start with the audience's task and follow the [deck mode](../SKILL.md#deck-mode) chosen in the brief. Evidence, template identity and export checks are shared; what gets designed first differs. Keep the facts in `plan/facts.md` and the page plan in `plan/storyboard.yaml` ([schema](storyboard.md)). See §7 for feedback and revision.

## 0. Discovery (需求調研: research first, then ask)
A topic alone ("Dify 企業介紹") does not say who the deck is for or what it must achieve, and
generic questions get generic answers. So:
1. **Scan** — 3–6 quick searches on the topic: what it is, current state and recent changes,
   typical audiences and use cases, competitors/alternatives, credible sources. Start `plan/facts.md`
   with what you find.
2. **Ask once** — at most 3 questions in one round (use the ask/clarification tool with options),
   each grounded in the scan, each with a recommended default, in this priority:
   - audience + goal: who reads it and what they should decide/do (options from the use cases found);
   - scope/emphasis: which aspects matter (options from the scan, e.g. 產品功能 / 導入案例 / 價格與部署);
   - length/mode: duration or page count, live talk vs reading deck.
   When no design system or style is given, offer the visual style inside this round — replace a
   question the request already answers, or add it as options of the length/mode question:
   卡片式資訊塊 (bento cards) / 開放式版面 (blocks, rules, whitespace) / 圖像主導 (photo-led).
   Choosing 卡片式 is the explicit request the scenario guides require before cards are used. For cards,
   the runnable briefing templates are the concrete options: 亮藍 (bright-blue, lively) / 墨藍象牙
   (ink-ivory, formal and restrained) / 霧綠 (sage-mist, calm and soft) / 玻璃 (ios-glass, modern,
   iOS-style material) / 清透 (clear, premium and restrained — the recommended default for a public
   research talk); previews in their folders.
3. **Skip** the questions when the request already fixes audience, goal and length, or brings a full
   document/outline — infer the rest. If the user says not to ask, take the defaults.
   Either way record inferred values in `brief.assumptions` and report them at delivery.
4. **Review only at the requested checkpoint.** For “先對齊”, show a short decision brief: audience and success criterion (including grading priorities), A/B/C and density, reference layers to keep or replace, and the sample that will prove the choice. Wait there if the user asked to confirm first. If they ask to review the model or layout, show the representative export with real content. When asked to proceed directly, do the same checks internally and continue. Do not ask again about decisions already made.

## 1. Design brief (decide before any page exists)
Fix these parameters from the request and the §0 answers, and write them to `storyboard.yaml`
`brief` (plus `topic`, `goal`, `language`, `design`):

| Parameter | Options | Drives |
|---|---|---|
| Audience | experts / informed public / general public | register, glossing, chart complexity |
| Delivery setting | live talk / independent reading / hybrid | viewing distance, presenter support, and what must remain on the slide |
| Duration | minutes | honor the user's time and page count; otherwise estimate from pace and deck mode |
| Min font | default 18pt for reading/hybrid decks, 24pt for large rooms; use the next allowed size when the brief says strictly greater | every authored text box |
| Register | academic / professional-accessible / casual | wording, titles |
| Output | PPTD + PPTX (+ PDF) | export path |

### Choose the design route

Record one route and why in the existing `brief.assumptions` prose. Delivery setting and theme are separate: a hybrid talk can use A, B or C. Individual pages can borrow another route's technique without changing the whole deck.

| Route and audience task | Order of work after the brief | First proof to render and review |
|---|---|---|
| **A / Reading · 高密度閱讀型圖文**: independently read, compare and verify | Evidence → claim → exhibit that shows the relationship → labels, source, scope and interpretation → page sequence. Use [visual patterns](visual-patterns.md) for annotated evidence, comparisons and worked examples. | One dense representative page with notes closed. A reader can explain the conclusion, point to a supporting mark, and find its source or decision-changing condition. |
| **B / Visual Storyboard · 視覺特化高精度建模分鏡**: understand one subject through successive states | Define a recurring subject and its editable parts → build one detailed reference model → plan the script and visible change in each shot together → test the sequence → expand. Use photos for context and native elements for important editable model parts and labels. | Render start, turning point and result. With narration muted, a viewer can recognize the same subject, identify the trigger and see its effect. Confirm that stable values and identity survive intended reframing. |
| **C / Fusion · 極簡俐落融合**: follow the visual live and still understand the decision later | Pick the deciding moment → compose a dominant model view or evidence graphic → attach just the comparison or condition needed → send secondary derivation to appendix or notes. | One decisive page must focus attention at projection size and remain readable with notes closed. If the request also needs a dense reading page and a recurring product sequence, prove both: the densest representative page and two consecutive frames around the deciding moment. Reuse an overlapping sample where it covers both. |

**Reference decisions.** Open the actual source or rendered version. Record keep/replace by layer: narrative and facts, layout, signature assets (portraits with names, original media and captions), component fidelity, and material. A praised device or illustration does not approve the old layout. Use `brief.assumptions` or a short `plan/art-direction.md`; no new schema. When a repository template is named, open its sample and use its actual build path. Record the template and revision used rather than inferring use from a similar palette.

Deck language: the user's explicit choice > the source material's main language > the conversation
language. Don't spend a question on it unless sources are multilingual with no main language or
conflict with the user's instruction; record per-page or per-section exceptions in the brief.

## 2. Content pass (facts + pyramid outline)
1. Research first; complete the evidence table `plan/facts.md` (`storyboard.md` §1: type, value,
   unit, period, exact source location, confidence, caveat/conflict, implication) before writing
   pages. Every on-slide number must come from it; estimated values are labelled 推估; missing values
   are labelled, not filled; conflicting sources are both kept; facts the research marks as outdated
   or disputed are not used as support.
2. Draft 2–3 alternative storylines (SCR by default for analysis, decision and proposal decks),
   compare them on sharpness, evidence strength, visual potential, density and audience fit, and
   mark the chosen one (`storyboard.md` §2).
3. Write the outline into `storyboard.yaml` top-down with the pyramid principle (`storyboard.md` §2):
   `governing_claim` → part `claim`s → page `title`s → `takeaway`s → `points` → `facts`.
   Each title is a complete claim (「碳定價上路：排放成本化，柴油車隊首當其衝」), not a topic
   (「研究背景」); the topic goes into the short chapter label.
4. Each takeaway ≤ 40 CJK chars. If you cannot write it, the page has no point — merge or cut it.
   Low-confidence or partial evidence gets a page `caveat`.
5. Register for the informed public: keep the technical term, gloss it once in parentheses, cut filler.
   Too colloquial: 「到底誰比較會省電？」 → professional-accessible: 「能源效率：同業比較下的相對表現」.
6. Run `storyboard.py check … --stage outline` and fix every error.

## 3. Extraction pass (「PPT 換頭術」: keep the information, refine the form)
Use these conversions when they clarify a relationship, especially in A. In B start from the editable model and state sequence; in C retain the exhibit and evidence that explain the decision. Preserve source facts; use notes or an appendix for support that does not change the slide's meaning.

| Raw text | Becomes |
|---|---|
| sentence with a figure | `stat`: big gradient number + small unit + gray label |
| 3–5 parallel items | numbered rows (`numdot`, a `list` module) or an uneven grid with icons (`reference/icons.md`) |
| a share / rate | `ring` or `bar` with target tick |
| a distribution | `segments` strip |
| before vs after | grouped columns, gray → blue |
| ranking of many items | horizontal bar chart (show representatives, summarize the rest in a note) |
| definitions | photo cards with one-line gloss and a role `pill` |
| timeline / literature | year + subject + method pill + one-line finding |
| key conclusion | the 重點 takeaway bar |

## 4. Storyboard pass (map claims or shots to pages)
1. For visual-led work, use [visual direction](visual-direction.md) to choose a composition and asset treatment before decoration. Then choose the exhibit (A), shot and state change (B), or focal view and evidence cue (C) before assigning regions. Record purpose and real content in the existing storyboard (`storyboard.md` §3). Use a named layout for compatible pages; use custom composition within template margins where model and scene geometry need it.
2. Write real draft copy and exhibit data in the existing `text` and `data` fields. For model-led pages, link the relevant state to its visible labels and speaker cue in a companion planning note. At the chosen reading size fix a fit problem by rewording, reflowing, or changing the layout.
3. Covers and section dividers stay low-density and title-led — no KPI cards or dashboards on a
   cover unless the user asks. Content density comes from the plan, never from smaller type.
4. Run `storyboard.py check … --stage layout`, then render the grayscale wireframe (`storyboard.md` §5). Check reading order, adjacent shots and crowded regions. The wireframe only checks placement. For the first proof, use the chosen template, representative photos, real labels and data, final-size type and the required editable model parts. Render from the exported PPTX and apply the route test in §1 before expanding. A polished cover does not clear a content or model proof.
5. **Scored design process.** Make each convergence show what was considered, what evidence or criterion changed the question, what the team chose, and the next test. Distinguish scenario assumptions, observed facts and planned tests. Keep the assessed reasoning in the main story; move supporting details only.
6. **Decoration pass** (`decoration.md`): keep the template’s material, typography and palette. Use visual motifs when they direct attention or connect pages. Give a model, scene or evidence graphic that already holds the focus room to carry it.

## 5. Build (apply the design to the storyboard)
1. Pick the design system (user-named preset, or self-directed). For a data briefing the runnable
   templates fit — `bright-blue` (public, lively), `ink-ivory` (defence, formal report), `sage-mist`
   (ESG, education), `ios-glass` (modern public talk, tech briefing), `clear` (premium, restrained public talk) under
   `design_system/academic/*-briefing` — use one only when specified or when the
   user approves it; it is then one argument, `Kit(..., theme="ink-ivory")`.
2. For decks > 5 pages write `build.py` on `scripts/pptd_kit.py` and load `plan/storyboard.yaml`. The four-call pattern below is for standard modular pages. For model shots, reuse the same editable component construction and change only the state or intentional framing indicated in the storyboard:
   ```python
   p = kit.page(); p.header(part_no, pg["title"], sub)
   p.modules(pg, frame=brief.get("frame", "region"))   # every module in its area, storyboard copy/data
   p.takeaway(pg["takeaway"], style="rule")             # "rule" (no container) or "bar"
   p.footer(n); p.save(f"{n:02d}_{pg['id']}.page")
   ```
   Decisions change in the storyboard first, then in the build. One grid, one palette, consistent
   offsets; keep the script in the project folder so revisions stay reproducible.
3. Theme: pass the palette as `Kit(..., theme={...})` — `bg`, `text`, `navy` (titles), `gray`, `blue`
   (primary accent), `cyan` (gradient partner; equal to `blue` for flat designs), `line`/`edge`,
   `white` (surface), `on_accent` (text on accent fills; dark for light accents such as lime),
   `feature` / `feature2` / `on_feature` (feature card; derived from `blue` / `cyan` when omitted).
   Number dots, segment and pill labels pick a readable color automatically.
4. Frame and decoration follow `decoration.md`: cards only when the design system uses them or the
   user chose them (§1, §6 — including card craft), otherwise `frame: region`; draw in the §7 order.

## 6. QA loop (repeat until clean)
```bash
python scripts/lint_pptd.py deck/deck.pptd --min-font 18      # static: bounds, font floor, overflow, orphans
python scripts/pptd2pptx.py deck/deck.pptd --force            # offline PPTX
python scripts/render_pptx.py deck/deck.pptx --cols 2         # PowerPoint (or LibreOffice) → PNG + overview + PDF
```
Read the `overview-<k>.jpg` sheets (6 slides each; `overview.jpg` for decks of 8 slides or fewer), then review key pages at full resolution. Repeat the §1 route check on the actual export: for A, trace a claim to its labeled exhibit with notes closed; for B, compare start, turning point and result, and select and change a meaningful model part or label in a separate copy of the PPTX; for C, confirm both projected focus and deciding evidence with notes closed. Fix the exhibit, model or composition before adjusting decoration. Known defect list:
- orphan last line (1–2 chars) or a line starting with 。，、 → reword / widen / `<p>` split
- text inside ring holes clipping the ring → caption below the ring
- bar chart drops every other category label (rows < 1.5 × font size) → fewer rows
- chart-engine legends clipped → manual text legend with colored ■
- CJK chart labels in a serif fallback → converter sets the East-Asian typeface (already handled)
- glyphs like ≠ ≒ overlapping at 18px → use words
- low card contrast, crowded edges (content < 16px from a card edge), uneven gutters
- trailing 。 on slide copy (the kit strips it automatically)
- `container`: text running past the card / panel / bar it sits on (canvas bounds passing is not enough)
- `collision`: two text boxes whose text overlaps (labels on diagrams, timelines, matrices)
- `icon`: Font Awesome `icon` elements — the offline converter skips them; use the SVG library (`icons.md`)
- `table`: `columnWidths` / `rowHeights` are ratios of the bounds summing to 1, not px (`kit.table`
  converts px for you); `cell`: cell text wrapping past its row height
- `chart`: series keys that are not PPTD (`color` → `fill`, `label` → `dataLabels: {show: true}`) and
  `encode` columns missing from `data.cols` — the converter would silently ignore them
- `contrast`: text vs. the fill behind it below 3:1 (PPTD px = pt, so 18px+ is WCAG large text);
  text over photos is not judged — check those on the render
- `scale`: with `--scale 18,20,26,30,…` every size must belong to the deck's declared type scale; the
  summary line lists the sizes in use — more than ~6 distinct sizes usually means hierarchy drift
- `plain`: a page with only text and thin rules — add its visual anchor or block decoration
  (`decoration.md`); a deck where every page passes can still look sparse, so judge the overview too
- `sparse`: a card whose content spans < 70% of its body height — compose 2–3 element kinds in it
  (`kind: stack`, `decoration.md` §6 card craft) or shrink the card
- `deco`: a pattern (faint rings, watermark icons, dot grids) under text or over a card's edge — move
  it into the card corner or drop it (`decoration.md` §9)

Fix in this order, re-rendering affected pages after each layout change: (1) wrong or missing data →
(2) canvas, container, overflow and clipping → (3) overlaps and collisions → (4) image clarity,
crop and ratio → (5) missing interpretation / takeaway / caveat → (6) hierarchy and readability →
(7) chart labels and notes → (8) consistency and polish. Wrong data or a missing page blocks delivery;
overflow, collisions and unreadable text must be fixed before review.

For revisions, compare changed slides with the approved baseline at the same scale. Check untouched
slides for drift and verify any protected names, portraits, speaker notes, source links and media.
In the export, check the actual font sizes and any required font parts, plus embedded media and
playback when a compatible viewer is available. Report any check that could not be done.

## 7. Responding to feedback (observed requests → concrete fix)
| Feedback | Fix |
|---|---|
| 字太小 / font too small | raise the floor (18+) in kit + lint; recompute box capacities; cut words, never shrink |
| 單調 / 沒設計感 / 沒有圖文並茂 | diagnose by route: restore an evidence-bearing exhibit in A, build the missing object or state change in B, or connect the decisive cue to the main visual in C; then revisit decoration |
| 太素 / 不夠美 / 沒有圖塊 | inspect the chosen template and hierarchy first; add a mark, crop or surface when it clarifies an object, action or relationship |
| 不夠精緻 / 數字太多看不出重點 / 每頁長得一樣 / 沒有收尾 | Set one first-read visual and a stable semantic palette. Retain all necessary comparison values with distinct labels; vary layouts with the content and finish with the audience’s next decision. |
| 沒有 vN 好 / 質感不對 / 想要更現代 | Compare actual renders and identify the layer at fault (§1). Preserve approved layers; change only the surface if the feedback concerns material alone. |
| 風格不統一 / 質感廉價 / 太平 | write down the chosen template’s color, type, surface and image treatment then apply it deck-wide; for B check the model across scenes and for C keep a consistent restrained composition |
| 自我迭代 / 再最佳化 | self-review (`decoration.md` §10.5): every decoration carries data or links pages; then UI/UX — header and progress, title-to-body separation, one gutter for cards and takeaway, every block in the same material; render and lint each round to 0 warnings |
| 沒有原稿（或範例）有設計感 / 卡片很空 | open an actual `sample_build.py` or worked page and compare the composition, scale and focal order; improve card craft (`decoration.md` §6) where cards are intended, otherwise fix the main visual or evidence hierarchy |
| 附錄太多 / 搞清主次 / 重點被淹沒 | Keep graded method steps and decisive conditions in the main story. Move only supporting details; set appendix length from the task rather than a fixed quota. |
| 重新審查 / 整體呈現再迭代 | review pass (`decoration.md` §12.2): 2×2 sheets of every page, a per-page list (lead number, takeaway, vocabulary, reveals, typed page numbers, repeated numbers), fixed in one build |
| 圖看不懂 / 點疊在一起 / 標籤擠成一團 | readable charts (`decoration.md` §12.1): ticks, labelled average lines, corner quadrant names, coinciding points as one labelled point, `free_spot` labels or numbered markers + roster card, lines broken behind labels |
| 需要講稿 / 現場報告 | speaker notes: `notes:` per page in the storyboard, `page.notes` in `build.py` (SKILL.md Step 5.9); one paragraph per page with the page's own numbers |
| 要密集閱讀文字 | apply A: put the claim, labeled exhibit, interpretation and decision-changing condition on the page; retain a source locator and move secondary calculations to the appendix |
| 頁數太多 | merge in `storyboard.yaml` to the §1 page budget; combine adjacent small topics into a `split` page |
| 邏輯不清 / 重點不明 | revisit §2: governing claim, part claims, claim titles; re-run the outline check |
| 卡片對比不好 | tinted canvas, border, shadow, title band, underline accent |
| 太白話 / too colloquial | §2.4 register: technical term + gloss, claim titles, remove questions/exclamations |
| 整體布局 | keep the chosen template’s visual identity; let the exhibit, shot or decision cue set the page hierarchy (§1, §4) |

## 8. Delivery
Deliver the PPTD project folder (+ `build.py` and `plan/` with `facts.md` and `storyboard.yaml`), the
PPTX and the PDF — after the final `render_pptx.py deck.pptx --embed-fonts --pdf-to deck.pdf` pass, to request
PowerPoint font embedding and produce the PDF. Inspect the saved PPTX before claiming embedding; then delete `.qa-images/`. Mention `brief.assumptions`, placeholders left for the user
(〔待填〕) and any approximate facts that need confirmation.
