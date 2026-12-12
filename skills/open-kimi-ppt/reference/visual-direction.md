# Visual direction: from reference to an editable scene

Read this before building a high-fidelity product scene, an image-led reading page, or a fusion deck. Use it when “too plain”, “cheap-looking”, or “doesn't feel like the reference” calls for a visual decision. For page patterns and native drawing methods, see [visual patterns](visual-patterns.md); for specific surface treatments, see [decoration](decoration.md).

## 1. Borrow a visual mechanism, not an adjective

Open the actual deck, template sample, or image. Identify the first, second and last thing you notice. Pick a mechanism to borrow (crop, scale contrast, annotation, lighting or material) and say where it will appear. Name what to leave behind. For example: “Use the low front angle and fine edge highlight from the product image; use labels close to the part from the service manual; leave out the manual's grid.” “Premium, cinematic, minimalist” alone does not tell a builder what to make.

Select a subject that can carry the point. Sketch two *different compositions* at low cost with the same content: e.g. a wide view with an inset vs. a tight crop with labels attached to the object. Choose the version that makes the relationship visible at a glance; do not compare two palettes on the same layout. For a small revision to an approved page, fix the affected layer without a new round of art direction.

## 2. Decide what belongs to the image, the model and the copy

- **Photo/illustration:** shows the place, object, gesture or texture. Direct the asset with an actual camera angle, crop, light direction and the part that must remain visible. For generated assets, ask for a clean, unlettered image with room for the intended overlay; add the copy in the deck. Use supplied people and source imagery when identity matters. Do not present an illustration as documentary evidence.
- **Editable geometry:** makes the relationship or changing state visible. Break a device into silhouette, material layers and the controls/display the story touches. A screen can use a dark outer frame, fine rim, recessed inner glass and one reflection placed off the text. Keep important values, controls, contours and labels editable; reuse one component for the sequence. A raster surface can carry fine texture beneath editable foreground shapes.
- **Text:** names the observation, consequence or choice. Attach the label to the evidence instead of repeating the picture in a detached card. Keep the condition and unit with the number. Spend detail on the part the audience must inspect, not on every edge.

If the subject needs multiple scenes, pin the object identity, dimensions, perspective, key landmarks and common values. Change the action or state. Move the camera only when the new view reveals something the previous one cannot show. Review the incoming and outgoing frames together.

## 3. One subject, three visual treatments

Example: an empty bowl weighs 120 g; bowl plus sample weighs 200 g. The net reading is 80 g. The drawing is a demonstration, not a verified instrument measurement.

| Route | Make this composition | Avoid |
|---|---|---|
| Reading | Keep the bowl and scale together at left. At right, align 120 g and 200 g to a shared zero; bracket only the 80 g extension. Use the caption to explain the subtraction, not echo the labels. | Three isolated number tiles: the reader has to reconstruct what was subtracted. |
| Visual storyboard | Keep the camera and bowl silhouette fixed. Show 120 g, press Tare to reach 0 g with the bowl still present, then add the sample and show 80 g. Accent only the active key in the middle shot. Add a close-up only if the action cannot be read. | Three different stock photos that make the same instrument look like three unrelated objects. |
| Fusion | Let the 80 g display lead. Place the compact equation 200 g − 120 g = 80 g beside the same instrument; draw the link from the deducted value to the empty bowl. | A large hero number with the evidence buried in notes, or a grid that makes the number, formula and picture compete. |

![Rendered study: the same editable scale shows 120 g, 0 g after Tare, then 80 g with the sample.](examples/visual_direction.jpg)

The [runnable example](examples/visual_direction.py) builds the storyboard as native shapes. The bowl,
the rim, the display and the key have independent roles. Try changing just the display value in the
exported PPTX. Run from the skill directory:

```sh
python reference/examples/visual_direction.py /path/to/study
python scripts/lint_pptd.py /path/to/study/visual-direction.pptd --min-font 19
python scripts/pptd2pptx.py /path/to/study/visual-direction.pptd --force
python scripts/render_pptx.py /path/to/study/visual-direction.pptx --cols 1
```

## 4. Diagnose the rendered draft before decorating it

| What it looks like | Change this first |
|---|---|
| Flat | If all regions have the same size and contrast, enlarge or crop the subject and quiet supporting regions before adding depth. |
| Cheap or busy | Remove conflicting bevels and repeated boxes. Choose one light direction, a narrow highlight and a contact shadow. Keep texture quieter under text. |
| Sparse or generic | Ask what the viewer cannot see yet: part, action, scale, comparison or consequence. Add that missing visual, not filler. Leave space around the reading path. |
| Dense but hard to read | Keep information that changes the conclusion. Move labels to their marks; align units and values; break the exhibit into a sequence if needed. Preserve the font floor. |
| Frames don't feel connected | Put the before/after renders side by side. Match camera, identity and unchanged data first, then highlight the state transition. |

Judge thumbnail size for focal order, projection size for the relationship, and full size for
edges, image crops and editable labels. Hide the title for a moment: the visual should still show
what differs or what matters. When comparing against a baseline, name the one visual improvement
you can point to before expanding it to the deck.
