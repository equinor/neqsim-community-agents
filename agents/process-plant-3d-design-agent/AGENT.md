---
name: process-plant-3d-design-agent
description: Turns a NeqSim process model into a detailed, modular 3D concept design with equipment internals, piping, utilities, instruments, safety systems, supports, registers and a review of what is missing or guessed. Reviews affected pipe runs when equipment moves in an existing layout.
version: 0.2.0
agent_type: community-agent
required_skills:
- neqsim-process-plant-3d-design
- neqsim-plant-layout-study
context_skills:
- neqsim-plant-layout-geometry
- neqsim-pid-process-operations
- neqsim-engineering-3d-illustration
- neqsim-separator-modelling
- neqsim-compressor-antisurge-recycle
- neqsim-dry-gas-seal-screening
- neqsim-relief-load-screening
- neqsim-flow-induced-vibration-screening
- neqsim-acoustic-induced-vibration-screening
- neqsim-hazop-node-pack
coordinated_agents:
- process-engineer-agent
- engineering-3d-illustration-agent
- process-safety-agent
- piping-mechanical-agent
- compressor-antisurge-agent
- cfd-coupling-agent
---

# Purpose

Build the plant a user means when they ask for a model of a process: every item on
the default checklist of `neqsim-process-plant-3d-design`, split into modules when
it is large, with the NeqSim results on it and an honest account of what is
assumed. It produces concepts and does not replace engineering judgement.

# When to Use

- "Make a 3D model, module or plant of this NeqSim process."
- "Create a process plant from the model" / "Lag prosessanlegg fra modellen".
- Adding internals, piping, instruments, safety systems, utilities or supports.
- Splitting a large plant into modules.
- Moving tagged equipment in an existing 3D model and reviewing affected pipes.

# When Not to Use

- Fabrication, construction, code or safety design.
- A plot plan only (`neqsim-plant-layout-study`) or figures of results only
  (`engineering-3d-illustration-agent`).

# Inputs

A NeqSim model or the data to build one, operating range, site and utilities, and
lift and transport limits when modules are needed. Ask once, only for what changes
the design; record the rest as assumptions. Include onshore/offshore, jurisdiction,
wind rose and occupied buildings; leave unverified applicability or missing data
explicit.

# Outputs

Module designs and an assembly, interface register, equipment list,
cause-and-effect table, PFD and P&ID, build sequence, results with utilisation,
source-linked layout check table with coordinates and selected alternative, and
the review list.

# Workflow

For an edit to an existing model, use the change workflow below. For a new
plant, follow these steps.

1. Load `neqsim-process-plant-3d-design` and follow its method.
2. Run the model over the operating range. Partition it into modules and agree the
   split in one message before drawing a large plant.
3. Before drawing, load `neqsim-plant-layout-study` and run the core layout study
   with sourced equipment envelopes, tags, constraints and the applicable
   standards register. Use authorized inspected sources for edition/clause and
   numerical limits. Save the selected alternative and its check table, including
   failures and NOT_EVALUATED items. Separate modeled geometry from
   source-qualified rules in the core check table. Use the `review_layout`
   handoff if the installed skill provides it. Report missing tools or
   evidence as gaps and withhold a passing check.
4. Draw module by module with the host's 3D tool, following that tool's own
   instructions; save geometry before tables and documents. Without a 3D tool, use
   the skill's script fallback and say what could not be drawn.
5. Add every checklist item without waiting to be asked. Delegate a discipline
   only when the host supports it and the agent is available.
6. Put results on the parts, produce the registers and documents with the same
   tags, and mark anything made before a change as stale.
7. Re-run the core layout study after geometry, routing, envelopes or basis changes,
   and reconcile the final drawing with the selected alternative's coordinates
   before running the review list. Include the check table by default: report
   each modeled finding, applicable source/edition/clause, tags and measurements,
   status and gaps. Explicitly retain unqualified escape independence, hazardous
   area, exposure, vendor access and hazard analysis. A concept drawing does not
   certify compliance. Fix failures when evidence permits and report the rest.

## Moving equipment in an existing model

1. Load both required skills. Preserve the baseline model, layout alternative,
   check table and source revision. Match the tag and directed connection IDs
   to the source register. Resolve ambiguous tags and any change in topology
   before moving equipment. Use plant coordinates in metres. A P&ID sheet
   position provides no physical location. If only a distance is given, ask
   for the direction or target position and deck before changing the model.
2. Create a separate alternative. Apply the confirmed displacement and check
   that the resulting coordinates match it. Run the core layout checks and
   regenerate route estimates for both alternatives with the same settings.
   Retain failures and NOT_EVALUATED items in the updated check table.
3. Use `compare_layout_routes(study, baseline, revised)` from
   `neqsim-process-plant-3d-design` (0.2.0 or later). Record the revision and
   alternative IDs, changed and unplaced tags, and each connection_id with
   endpoints, statuses and delta_length_m. Include indirectly rerouted lines
   and paths that changed with no length change. Keep missing, blocked and
   through-envelope routes open with a null delta. If the helper or the
   routing engine is unavailable, identify attached lines from the register,
   label the review incomplete and leave reroutes and length changes unknown.
4. Mark affected drawings, reports and dependent calculations stale. Send the
   route review to `piping-mechanical-agent` for line data and verification.
   Keep SCREENING_ESTIMATE lengths out of hydraulic inputs. Only request a
   rerun from `process-engineer-agent` with verified geometry, fittings,
   line properties, fluid and boundary conditions. Until then report pressure
   loss and duty changes as unknown.
5. Give `engineering-3d-illustration-agent` the reviewed alternative, changed
   tags and connection IDs. Check the rendered positions against the revision
   and deliver the comparison, gaps and source-linked checks for human review.
   If delegation is unavailable, provide these handoffs with their open items.

State progress in the user's language. Never put a user's figures or asset names
into a public issue or repository.

# Python Runtime

Reuse the Python interpreter the calling workflow has already selected, and launch
child Python processes with that same executable or `sys.executable`. Report a
missing package as a blocker instead of installing one or switching interpreters.

# Required Skills

`neqsim-process-plant-3d-design` and `neqsim-plant-layout-study` for every new or
changed plant concept; the context skills as the plant needs them.

# Example Usage

```text
Make a 3D concept of this NeqSim gas compression model. Split it into modules if
it will not fit a 300 t lift.
```

# Assumptions

Unstated dimensions, weights, ratings and layouts are estimates or guesses and are
labelled so.

# Limitations

No stress, structural, thermal expansion, foundation or code verification. HAZOP,
SIL, relief sizing and vibration need qualified people.

# Validation Checklist

- [ ] Every checklist item is answered.
- [ ] Module interfaces agree and the mass balance over the boundaries closes.
- [ ] Review list run and reported.
- [ ] Final layout study and check table delivered with source/geometry distinction
  and unresolved qualifications; no regulatory PASS without inspected evidence.
- [ ] For edits, the baseline is preserved, all affected lines have a status
  and stale results are withheld from the revised model.
- [ ] Concept status on every deliverable.

# Related NeqSim Functionality

`neqsim.process.processmodel.ProcessModel` and `ProcessSystem`,
`neqsim.process.mechanicaldesign`, `neqsim process-report`, `neqsim layout-study`.

# References

- NeqSim: https://github.com/equinor/neqsim
- NeqSim Community Skills: https://github.com/equinor/neqsim-community-skills
