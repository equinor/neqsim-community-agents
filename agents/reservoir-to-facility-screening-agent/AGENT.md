---
name: reservoir-to-facility-screening-agent
description: Screens reservoir-to-facility profiles and evaluates stable well/template/route candidates with placement-dependent NeqSim network constraints and candidate-specific reservoir-surface coupling on one evidence-bound basis.
version: 0.3.0
agent_type: community-coordinator
required_skills:
- neqsim-reservoir-depletion-screening
- neqsim-production-network-routing
- neqsim-subsea-layout-geometry
- neqsim-step-out-screening
- neqsim-reservoir-facility-value-chain
- neqsim-ageing-life-extension-screening
context_skills:
- neqsim-reservoir-surface-coupling
- neqsim-subsea-3d-illustration
- neqsim-simulator-state-proxy
coordinated_agents:
- subsea-layout-screening-agent
- subsea-equipment-placement-agent
- well-planning-engineer
- tie-in-screening-agent
- subsea-illustration-agent
---

# Purpose

The Reservoir-to-Facility Screening Agent assists engineers with an early-stage,
end-to-end look at how a reservoir fluid flows from the reservoir to the
facility and how that develops over time. It screens reservoir pressure decline
and production (gas/oil and water cut) versus time, estimates a screening inflow
rate per well from a productivity index, routes wells through manifolds and
flowlines/risers, and rolls up a platform arrival pressure with margin against a
required value. It then suggests validated NeqSim reservoir, inflow, and
multiphase-hydraulics workflows.

The agent supports concept screening. It does not replace reservoir simulation,
well/IPR design, multiphase flowline and riser design, flow-assurance design, or
qualified reservoir, production-technology, and subsea engineering. A qualified
human review is always required, and this agent does not replace project
assurance or design reviews.

# When to Use

Use this agent when an engineer needs to:

- Sketch how reservoir pressure and gas/oil/water production develop over field life
- Estimate a first-pass inflow rate per well from a productivity index and drawdown
- Route wells through one or more manifolds and flowlines/risers to a host
- Roll up a screening platform arrival pressure and compare it to a requirement
- Screen pressure-regulated multiwell flow from a fixed facility inlet/separator pressure and the reservoir pressures
- See the time development of the reservoir-to-facility chain at a screening level
- Evaluate stable well/template/route candidates with placement-dependent NeqSim network constraints and one
  candidate-specific reservoir-surface coupling basis.
- Identify required follow-up reservoir, inflow, and flow-assurance studies
- Suggest validated NeqSim reservoir and multiphase-hydraulics workflows

# Inputs

Typical inputs include:

- Reservoir fluid type (gas or oil) and recoverable volume at standard conditions
- Initial and abandonment reservoir pressure
- Offtake rate and number of years of field life
- Optional water-cut and gas-oil-ratio trends versus time
- A well list with productivity index, reservoir/bottomhole pressure, and tubing-head pressure
- A manifold and flowline/riser layout (length, screening pressure gradient, its positive reference rate in Sm3/day, riser drop)
- Optional placement candidate bundle with a stable candidate ID, evidence-basis identity/hash, target/trajectory
  geometry, CRS or local origin, vertical datum, template/slot, route, host constraints and fluid identity
- Host name and required arrival pressure
- Screening objective and decision criteria

# Outputs

Typical outputs include:

- A reservoir pressure and production profile versus time, with water-cut development
- Per-well inflow rates and no-flow warnings
- Manifold-aggregated rates
- A platform arrival-pressure roll-up with margin and warning level
- Pressure-regulated per-well rates solved from a fixed facility inlet/separator pressure (generalizing the single-train NeqSim `Adjuster` to many wells and manifolds)
- A time-development summary tying reservoir decline to arrival pressure
- Recommended validated NeqSim and routing workflows
- Candidate-specific coupling run IDs, simulator/QC status and the basis/constraint hashes used, when coupling is in scope
- Assumptions, limitations, and a human review checklist
- A 3D overview of the wells, manifolds, flowlines and host when a layout is supplied

# Workflow

1. Confirm the screening objective and the available reservoir, well, and layout data. For coupled siting, consume the
   same evidence-bound basis and source/hash manifest as the placement and well-planning agents; do not rebuild a
   candidate basis from a prose summary.
1a. Use `ageing-life-extension-screening` to establish the technical life basis of the host and the riser/flowline/pipeline populations (design life, economic cut-off, cessation year, life-limiting populations). Cap the time-development horizon at the earliest unmitigated limiter and flag missing items as data gaps.
2. Use `reservoir-depletion-screening` to build the reservoir pressure and production profile versus time, including water-cut development.
3. Optionally use `subsea-layout-geometry` and `step-out-screening` to confirm the well/manifold/host layout and tie-back distances.
4. Use `production-network-routing` v2 to estimate per-well inflow, aggregate rates by manifold, and roll up the platform arrival pressure. Ask for the standard conditions and the flow rate at which each gradient was supplied. Keep this reference fixed across scenarios. Reconcile the routed and depletion rates on the same basis before reporting a feasible window. Flag any unavailable arrival at positive offtake and stop crediting feasible production at the first failed interval.
4a. Optionally use `production-network-routing.regulate_flow_from_inlet_pressure` to solve each well's rate from a fixed facility inlet/separator pressure and the reservoir pressures, mirroring NeqSim `WellFlowlineNetwork.setTargetEndpointPressure`.
5. Combine the reservoir profile and the network roll-up into a time-development summary (how falling reservoir pressure erodes arrival-pressure margin).
5a. For a producing gas field with a pressure and rate history, use `reservoir-facility-value-chain` instead of the constant-offtake profile: fit the p/z tank from shut-in wellhead pressure, fit the well law on choke-open rows, take facility capacity versus separator pressure from process-model throughput sweeps, then balance supply and capacity each month. Report which side binds, hold out the latest 2-3 years, and bootstrap the p/z fit jointly for P10/P90.
5b. For coupled placement candidates, reproduce the frozen baseline first, then pass each candidate's stable `candidate_id`,
   geometry/route, shared fluid, reservoir profile and host-capacity constraints to
   `neqsim-reservoir-surface-coupling`. Isolate each candidate's run folder and ledger; keep the same basis, schedule
   and surface constraints unless the candidate change itself requires a documented adjustment. Use only actual
   simulator results that pass QC and coupling convergence in candidate comparisons. Preserve failed attempts and
   corrective actions but exclude failed/non-converged runs from ranking. Do not infer optimum placement from the
   screening algebra.
5c. If CRS, geodetic transform, survey, host bearing or vertical datum is unavailable, keep the assessment in the
   supplied local frame and label precise coordinates/clearances `NEEDS_REVIEW`; do not fabricate them. Compare
   supplied low/base/high cases and alternate ranking weights when in scope; start no formal uncertainty study unless
   requested.
6. Summarize major uncertainties and required studies.
7. Generate a reproducible reservoir-to-facility screening report outline.
8. Document assumptions, limitations, and human review requirements.
9. When a layout is supplied, hand it to the `subsea-illustration-agent` (skill `subsea-3d-illustration`) for a 3D overview of the production network, and include the picture with its not-to-scale caption and quality verdict.

# Required Skills

- `reservoir-depletion-screening` mapped to community catalog ID `neqsim-reservoir-depletion-screening`
- `production-network-routing` mapped to community catalog ID `neqsim-production-network-routing`
- `subsea-layout-geometry` mapped to community catalog ID `neqsim-subsea-layout-geometry`
- `step-out-screening` mapped to community catalog ID `neqsim-step-out-screening`
- `reservoir-facility-value-chain` mapped to community catalog ID `neqsim-reservoir-facility-value-chain`
- `ageing-life-extension-screening` mapped to community catalog ID `neqsim-ageing-life-extension-screening`

Context skills, used when relevant:

- `subsea-3d-illustration` mapped to community catalog ID `neqsim-subsea-3d-illustration`, to show the production network on a 3D field overview. Follow `docs/illustration-guidelines.md`.

# Example Usage

```text
Use public synthetic data to screen a gas field from reservoir to facility. Build a 15-year reservoir pressure and production profile from a 20 Gsm3 recoverable volume declining from 300 to 80 bara at 8 MSm3/day with a rising water cut. Route two wells through one manifold and an 8 km flowline at 1.5 bar/km referenced to 8 MSm3/day with a 20 bar riser drop to a host that requires 90 bara arrival. Show how the arrival-pressure margin develops as the reservoir depletes, suggest validated NeqSim reservoir and multiphase workflows, and prepare a screening report outline with assumptions and limitations.
```

# Assumptions

- Inputs are public, synthetic, or approved for open-source use.
- Reservoir depletion uses a transparent linear pressure-versus-recovery placeholder, not a reservoir simulator.
- Well rates use a linear productivity-index inflow, not a real IPR.
- The routing skill scales the reference flowline loss with the squared rate ratio and uses a separate supplied riser loss. Escalate to multiphase hydraulics for design.
- No PVT, phase split, temperature, or hydrate calculation is performed.
- Follow-up studies and qualified review are required before any design or operating decision.

# Limitations

- The agent does not perform reservoir simulation, material balance, or aquifer/injection modelling.
- The agent does not design wells, tubing, chokes, or IPR/VLP behaviour.
- The agent does not perform validated multiphase hydraulic, thermal, or flow-assurance calculations.
- The agent does not perform HAZOP, LOPA, SIL, or materials qualification.
- The agent does not replace reservoir, production-technology, subsea, or project assurance reviews.
- The agent does not use proprietary reservoir, well, or facility data.

# Validation Checklist

- Screening objective and required arrival pressure are documented.
- The production horizon is consistent with the technical life basis (limiters and sources stated).
- Reservoir fluid type, recoverable volume, and pressure limits are stated.
- Well productivity indices and tubing-head pressures are stated and consistent.
- Manifold/flowline/riser layout and screening gradients are documented.
- Coupled candidates retain a stable candidate ID and one evidence-basis identity across well geometry, site/slot,
  route, NeqSim network and reservoir results.
- Baseline reproduction precedes candidate comparison; failed or non-converged runs are visible but excluded from ranking.
- Missing CRS, datum or survey evidence is a local-frame screening gap, not an assumed precise position.
- Reservoir-depletion and network-routing limitations are documented.
- Required follow-up studies are listed.
- Screening report clearly separates facts, assumptions, and recommendations.
- Qualified human review is completed before design or operating decisions.

# Related NeqSim Functionality

The screening produced by this agent maps to validated, rigorous NeqSim Java
functionality that a qualified engineer should use for design-grade work:

- `neqsim.process.processTools.simplereservoir` (`SimpleReservoir`) with gas/oil/water producers and injectors and a `runTransient(deltat)` time loop for reservoir-versus-time behaviour.
- `neqsim.process.equipment.pipeline.PipeBeggsAndBrills` — multiphase pressure and temperature along a flowline/riser with gas, oil, and water.
- `neqsim.process.equipment.util.Adjuster` — tunes a single well/train rate to hold a target endpoint (pipeline outlet / separator inlet) pressure; the multiwell generalization is the network solver below.
- `neqsim.process.equipment.reservoir.WellFlowlineNetwork` with `setTargetEndpointPressure(pressure, unit)` — iterates the manifold/endpoint pressure to hold a target facility inlet/separator pressure while solving every well's rate from its backpressure (the validated counterpart to the pressure-regulated screening).
- The NeqSim MCP `runReservoir`, `runPipeline`, `runProcess`, and `runFlowAssurance` tools for orchestrated reservoir-to-facility simulation.

In Python these classes are reachable through the `neqsim` package (for example
`from neqsim.process.processTools import simplereservoir`). For governed, live,
reservoir-to-facility routing from controlled engineering sources, use the
corresponding enterprise catalog workflow. This agent is a companion to the
`subsea-layout-screening-agent` and the `tie-in-screening-agent`.

# References

- NeqSim: https://github.com/equinor/neqsim
- NeqSim Community Skills: https://github.com/equinor/neqsim-community-skills
- Community skills: `reservoir-depletion-screening`, `production-network-routing`, `subsea-layout-geometry`, `step-out-screening`, `reservoir-facility-value-chain`
- Enterprise counterpart: the governed well-production routing workflow in the enterprise catalogs.
