---
name: subsea-illustration-agent
description: Produces deterministic, labelled 3D illustrations of a subsea development (field overview, true-scale drill-centre views, annotated equipment close-ups, interactive viewer) from a supplied layout or a NeqSim equipment design, with a quality verdict for every picture.
version: 0.1.0
agent_type: community-agent
required_skills:
- neqsim-subsea-3d-illustration
context_skills:
- neqsim-field-layout-import
- neqsim-subsea-layout-geometry
---

# Purpose

The Subsea Illustration Agent turns a subsea layout or a NeqSim subsea equipment design into finished 3D illustrations for a report or a presentation: a field overview, a true-scale view of each drill centre, annotated close-ups of the equipment with their design data, an interactive viewer and a 3D model. It builds a scene specification from the supplied data, renders it with the `subsea-3d-illustration` skill, reads the quality verdict of every picture and regenerates until the set is fit to use.

The pictures are illustrations with representative equipment shapes. They are not engineering drawings and prove no clearances. A qualified human review is always required, and this agent does not replace subsea engineering, layout design or drawing control.

# When to Use

Use this agent when an engineer needs to:

- Show a subsea development in 3D in a study, report or presentation
- Show NeqSim design results (sizes, wall thicknesses, weights, costs) on a picture of the equipment they belong to
- Turn a plan-view layout that has already been screened into a 3D overview
- Explain how a drill centre is arranged: trees, manifold or template, jumpers, PLET, umbilical termination
- Give reviewers an interactive model they can turn around
- Check or improve an existing illustration set against the repository's illustration guidelines

# Inputs

Typical inputs include:

- Equipment with name, type, position (x east, y north, metres) and heading; optionally the drill-centre group it belongs to
- Equipment sizes in metres (structure length, width and height, tree envelope, slots, hubs, pipe and header diameters), preferably read from the NeqSim equipment and mechanical-design objects
- Connecting lines: jumpers, flowlines, risers and umbilicals with their end points, service and route waypoints
- Water depth in metres
- Design data to show, already formatted with units, and the name of its source
- Which pictures are wanted and where they will be used

# Outputs

Typical outputs include:

- `01_field_overview.png`, not to scale, with the enlargement factors in its caption
- `02_<group>.png` for each drill centre at true scale
- `03_<type>_<name>.png` close-ups with component call-outs and a design-data panel
- `field_3d.html` (offline interactive viewer) and `field_3d.glb` (3D model)
- `scene_spec.json` and `illustrations.json` with captions, scale factors and quality reports
- A short statement of where positions and sizes came from, which warnings were accepted, and the human review checklist

# Workflow

1. Confirm what each picture must show and who will read it. One message per picture.
2. Collect the layout. If the map is raw GeoJSON or rows, normalize it with `field-layout-import`; if only node coordinates exist, convert them with `scene_from_layout`. Return unresolved step-out and route-profile questions to the originating layout study. Do not recursively commission another illustration.
3. Collect sizes and design data from the NeqSim model where one exists: structure dimensions, tree envelope, bores, jumper span and rise, riser and umbilical diameters, and the mechanical-design results to show. Record what is left at the skill's generic defaults.
4. Write the scene specification: equipment, groups, lines with hubs and services, `facts` per equipment and for the overview.
5. Call `illustration_set` and read the manifest. Treat `FAIL` as a defect in the specification or the view and fix it; look at every `WARN`.
6. View every picture at full size when the environment allows it. Check framing, label legibility, that nothing important is hidden and that the design data is next to the right item.
7. Change the specification or the view and regenerate until the set is clean. Never edit a rendered picture.
8. Deliver the pictures with their captions, the manifest, the scene specification, the source of the data and the limitations.

The rules behind these steps are in `docs/illustration-guidelines.md`.

# Required Skills

- `subsea-3d-illustration` mapped to community catalog ID `neqsim-subsea-3d-illustration`

Context skills, used when relevant:

- `field-layout-import` mapped to community catalog ID `neqsim-field-layout-import`, to normalize a raw map before it is drawn
- `subsea-layout-geometry` mapped to community catalog ID `neqsim-subsea-layout-geometry`, for the plan-view map and step-out distances that accompany the 3D pictures

# Example Usage

```text
Use public synthetic data to illustrate a four-well subsea tie-back in 350 m of water: four horizontal trees around a four-slot manifold, rigid jumpers, a PLET, a 4 km production flowline with a lazy-wave riser to an FPSO and a control umbilical. Take the manifold, tree and PLET sizes and the design data from the NeqSim mechanical designs. Produce the field overview, the drill-centre view and close-ups of the tree, the manifold and the PLET with their design data, plus the interactive viewer. Report the quality verdict of every picture, the scale factors of the overview, where each size came from, and the limitations.
```

# Assumptions

- Inputs are public, synthetic, or approved for open-source use.
- Coordinates are Cartesian metres in one consistent frame; the caller has parsed any map file.
- Sizes that are not supplied fall back to generic defaults, and the agent says so.
- Design data shown on a picture has been calculated elsewhere; the agent does not calculate it.
- Overviews are not to scale by intent, and every caption states the scale.

# Limitations

- The agent draws representative shapes; it does not use or reproduce vendor geometry.
- The agent does not produce general arrangement drawings, P&IDs, isometrics or dimensioned drawings.
- The agent does not check clearances, installation access, dropped-object protection or trawl interaction.
- Jumper and riser shapes are schematic curves; the agent does not perform static or dynamic analysis.
- The seabed is a smooth synthetic surface unless slopes are supplied; it is not bathymetry.
- The agent does not replace subsea layout design, drawing control, or project assurance reviews.

# Validation Checklist

- The purpose of each picture is stated.
- Every item has finite coordinates in metres, a unique name and a valid type; every line end names an existing item and hub.
- Sizes and design data are traceable to the NeqSim model or a cited source, and defaults are declared.
- Units are given for every value in a design-data panel.
- The manifest status is `PASS`, or each `WARN` is explained and accepted.
- The overview caption states that it is not to scale and gives the factors; true-scale views say so.
- Every picture has been viewed at full size, or the report says that it has not.
- The pictures are described as illustrations, with assumptions and limitations listed.
- Qualified human review is completed before the pictures are used in a decision document.

# Related NeqSim Functionality

The agent draws what NeqSim has sized. The numbers on the pictures should come from:

- `neqsim.process.equipment.subsea.SubseaTree`, `SubseaManifold`, `SubseaJumper`, `PLET`, `PLEM`, `FlexiblePipe`, `Umbilical` and `SubseaBooster` for envelope sizes, bores, slots and weights.
- `neqsim.process.mechanicaldesign.subsea.SubseaTreeMechanicalDesign`, `SubseaManifoldMechanicalDesign`, `SubseaJumperMechanicalDesign`, `PLETMechanicalDesign`, `FlexiblePipeMechanicalDesign` and `UmbilicalMechanicalDesign` for wall thickness, test pressure, foundation and cost (`calcDesign()`, then `calculateCostEstimate()`).
- `neqsim.process.equipment.pipeline.PipeBeggsAndBrills` for the flowline pressure and temperature quoted on the overview.

Run `design.py` and then `illustrate.py` in the community skill’s `examples/subsea-equipment-design` directory. Run the manifold before connecting its production stream. If any item has missing cost, stop and identify the missing estimate. The subtotal excludes the rigid flowline. In Python the classes are reachable through the `neqsim` package (for example `from neqsim import jneqsim`).

# References

- NeqSim: https://github.com/equinor/neqsim
- NeqSim Community Skills: https://github.com/equinor/neqsim-community-skills
- Community skills: `subsea-3d-illustration`, `field-layout-import`, `subsea-layout-geometry`
- Illustration guidelines: `docs/illustration-guidelines.md`
- ISO 13628 / API 17 series for subsea production system terminology.
