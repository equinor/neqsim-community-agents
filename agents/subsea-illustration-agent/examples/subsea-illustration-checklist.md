# Example: Subsea Illustration Checklist

This example uses public, synthetic data only. It shows how the Subsea Illustration Agent turns a sized subsea tie-back into an illustration set. The pictures are illustrations, not engineering drawings.

## Scenario

A four-well tie-back in 350 m of water has been sized with NeqSim. The report needs a field overview, a picture of the drill centre and close-ups of the tree, the manifold and the PLET.

Public synthetic inputs (Cartesian metres, host at the origin):

- FPSO: x=0, y=0, heading 70 degrees
- Manifold M-1: x=3700, y=1500, 25 x 12 x 6 m, four slots, gravity base, export end facing the host
- Trees XT A-1 to A-4: 5 m high, 3 m wide, each one jumper span (26 m) outside its manifold slot
- Flowline PLET: 6 x 4 x 3 m, one export-jumper span (32 m) from the manifold
- UTA near the manifold; umbilical and 10 in production flowline routed to the FPSO
- Design data from the NeqSim mechanical designs (bore and header walls, test pressure, weights, costs)

## Illustration Steps

1. State the message of each picture: the system, the arrangement, the item.
2. Write the scene specification: equipment with sizes from NeqSim, groups, lines between named hubs, `facts` with units.
3. Run `illustration_set(spec, out_dir, facts_title="NeqSim design data")`.
4. Read `illustrations.json`: overall status, per-picture messages, scale factors.
5. View each picture at full size. Check that the trees sit outside their slots, that jumpers do not cross a structure and that the panel is next to the right item.
6. Change the specification or the view for anything that fails or looks wrong, and regenerate.
7. Deliver pictures, captions, manifest and specification with the source of each size.

## Expected Output Outline

- Six pictures: overview, drill centre, manifold, tree, PLET, UTA; all `PASS`
- Overview caption of the form "Not to scale: subsea equipment enlarged up to x28; drill-centre spacing x17; host x3.5; ..."
- True-scale statement on the drill-centre view and the close-ups
- Design-data panels headed "NeqSim design data" with units on every value
- `field_3d.html` and `field_3d.glb`
- Sources: sizes from the NeqSim equipment objects, positions from the layout rule, shapes generic
- Limitations and a human review checklist

A worked version of this scenario is the community skill example `skills/subsea/neqsim-subsea-3d-illustration/examples/subsea-equipment-design`. The output is an illustration set only and requires qualified human review before it is used in a decision document.
