# Subsea Illustration Agent

The Subsea Illustration Agent produces deterministic 3D illustrations of a subsea development from a supplied layout or a NeqSim equipment design: a field overview, true-scale drill-centre views, annotated equipment close-ups with a design-data panel, an offline interactive viewer and a glTF model. Every picture comes with a PASS / WARN / FAIL quality verdict, and the agent regenerates from the scene specification until the set is clean.

The pictures are illustrations with representative shapes, not engineering drawings. A qualified human review is always required, and this agent does not replace subsea layout design, drawing control or project assurance reviews.

## Required Skills

- `subsea-3d-illustration` (`neqsim-subsea-3d-illustration`)

Context skills: `field-layout-import` (`neqsim-field-layout-import`), `subsea-layout-geometry` (`neqsim-subsea-layout-geometry`).

## Public Scope

All inputs must be public, synthetic, or approved for open-source use. Equipment shapes are generic; no vendor geometry or company layout is contained in the agent or its skill. Sizes and design data shown on the pictures must come from the supplied design, for example a NeqSim mechanical design, and remain the responsibility of the engineer.

## Related Agents

The `subsea-layout-screening-agent` prepares and screens the layout that this agent draws. The rules this agent follows are in [docs/illustration-guidelines.md](../../docs/illustration-guidelines.md).
