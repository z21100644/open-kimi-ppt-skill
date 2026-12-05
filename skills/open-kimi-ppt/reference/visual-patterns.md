# Visual patterns for reading and presenting

Choose each page's layout by the relationship the audience needs to see. These patterns work with the current theme, card or open-region frame, and evidence-first storyboard. Use one dominant visual and make each supporting block add information the viewer cannot get from that visual alone.

| Reader needs to see | Page pattern | Build with |
|---|---|---|
| Where an observation happened and what it means | **Annotated scene + observation list.** Give the scene the larger region, put numbered anchors on specific objects or areas, and repeat the same numbers beside short observations. | `split-2-1`, `Page.annotated_image`, `list` |
| Where work waits, loops or changes hands | **Process + interruption points.** Use a shared sequence across the page. Attach each interruption to its stage and show its trigger, pending state or next action directly beneath it. | `diagram` or `Page.steps`; align notes to its nodes; use a written label as well as an accent for an interruption |
| What changes when assumptions change | **Scenario comparison + decision condition.** Put the same options in the same rows across scenarios, with visible units and direction. Pair the matrix with the condition that changes the preferred option. Use a rank-flow graphic only when changes in rank are the main evidence. | `split-2-1`, `table` and `list`; `rank` for one scenario; `dumbbell` for two comparable values |
| How a calculation turns inputs into a result | **Calculation strip + worked example.** Put input, operation and output on one line. Under it, show a worked example on the left and the denominator, measurement boundary or exception on the right. | `hero-split` or custom grid, `Page.title_text`, `stat`, `text`; keep operators and units visible |
| What the data show and what affects the decision | **Evidence chart + interpretation rail.** Give the chart the primary area. Use the rail for a threshold, scope, exception or concrete next decision. | `main-stack` or `split-2-1`, `chart` and `stat` or `list` |

For a reading deck, keep the claim, graph labels, units, evidence scope and key qualification on the page. Carry detailed tables and methods in the appendix. For a live or hybrid deck, an opening question can point to the evidence page and be resolved there and in the closing recap. Generate references with `Storyboard.page_numbers()`. Use a legend only when marks need decoding. Place it at the marks it explains when space allows.

## Abstracting a reference deck for reuse

Identify the repeated reading order, spatial relationships and which shapes carry meaning. Write the page as a pattern with replaceable roles. Build reusable examples from fresh copy, invented data and newly created or authorized artwork. Keep source decks and renders out of the example folder. Before sharing, inspect the changed files and any generated deck for carryover in copy, labels, media, notes, alternate text, links, filenames and package properties.

For annotated evidence, store anchor pairs in source-image fractions from the top left. `Page.annotated_image(x, y, w, h, src, anchors)` fits a local image to its region without cropping. It numbers anchors in list order and keeps markers editable. Use 1–6 distinct anchors with room between markers, place the paired `list` in the adjacent region, and inspect the mapping on the exported slide. When the subject gets cropped or replaced upstream, measure the coordinates on the final image. In the storyboard, use `kind: image` with `data.src` for the evidence region and describe the marker mapping in `decor`; draw the anchors in the page's build function.

## Runnable example

Run from the installed skill directory. The example builds five pages with fictional service data and generates its own synthetic illustration. It uses the normal kit and offline converter.

```sh
python reference/examples/visual_patterns.py /path/to/sample
python scripts/lint_pptd.py /path/to/sample/visual-patterns.pptd --min-font 18
python scripts/pptd2pptx.py /path/to/sample/visual-patterns.pptd --force
python scripts/render_pptx.py /path/to/sample/visual-patterns.pptx --cols 2
```
