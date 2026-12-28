# Illustration Guidelines

How agents in this repository make pictures that are good enough to put in a report. The rules apply to every agent that delivers a figure; the subsea examples use the `neqsim-subsea-3d-illustration` skill and the `subsea-illustration-agent`.

A good engineering illustration is correct, legible and honest about what it is. It is produced from data by a tool, so it can be regenerated when the data changes.

## The rules

1. **One message per picture.** Decide what the reader should see (the whole system, how a drill centre is arranged, what one item consists of) before choosing a view. Make several pictures instead of one crowded picture.
2. **Draw from the data.** Positions, sizes and values come from the layout, the NeqSim model or a cited document. Do not type numbers into a picture from memory, and do not let a picture show a size the calculation does not support.
3. **Say where the numbers come from.** Head a design-data panel with its source ("NeqSim design data"). Format values with units.
4. **State the scale.** An overview of a field is not to scale; the caption must say so and give the enlargement factors. Views that are to scale say that too. Never crop the caption off.
5. **Colour carries meaning.** Line colours identify the service and are explained in a legend. Do not recolour for decoration.
6. **Label what the text names.** Use the same names and tags in the picture as in the report. Every label must point at something that is visible.
7. **Check objectively, then look.** Use the tool's quality report: `FAIL` means the picture does not show what it claims and must be regenerated; `WARN` must be looked at. When the picture can be viewed, view it at full size before it is used, also on `PASS`.
8. **Fix the input, never the image.** Change the specification or the view and render again. A retouched picture cannot be reproduced.
9. **Call it what it is.** These pictures are illustrations with representative shapes. They are not general arrangement drawings, they prove no clearances and they must not be presented as vendor geometry.
10. **Record how it was made.** Keep the scene specification and the manifest (captions, scale factors, quality reports) next to the pictures so that a reviewer can regenerate them.

## Standard set for a subsea development

| Picture | Shows | Scale | Typical use |
| --- | --- | --- | --- |
| Field overview | Host, drill centres, flowlines, risers, umbilicals | Not to scale, factors in caption | First figure of a study or presentation |
| Drill-centre view | Trees, manifold or template, jumpers, PLET, UTA | True scale | Explaining the arrangement and tie-ins |
| Equipment close-up | One item with its main components called out and its design data | True scale | Equipment section of a report |
| Interactive viewer | The whole scene, to orbit and zoom | As the overview | Review meetings |

`illustration_set(spec, out_dir)` in `neqsim-subsea-3d-illustration` writes this set and an `illustrations.json` manifest in one call.

## What to report with the pictures

- The file names, captions and overall status from the manifest.
- The scale factors of the overview.
- Any `WARN` message and why it was accepted, or what was changed to clear it.
- The source of the positions and sizes (supplied layout, NeqSim design, defaults).
- That the pictures are illustrations and that qualified human review is required before they are used in a decision document.

## Common faults

| Fault | Why it matters | What to do |
| --- | --- | --- |
| True-scale overview of a kilometre-wide field | Equipment is smaller than a pixel | Let the tool choose the overview scales |
| Overview without the "not to scale" caption | Readers take distances from the picture | Keep the caption strip |
| Default equipment sizes with real tags | The picture claims a size nobody calculated | Take sizes from the design, or say that shapes are generic |
| Label on a hidden item | The picture claims to show something it does not | Change the view or give the item its own close-up |
| Too many labels in one view | Nothing can be read | Label a subset or split the view |
| Picture edited after rendering | Cannot be reproduced or reviewed | Change the specification and regenerate |
