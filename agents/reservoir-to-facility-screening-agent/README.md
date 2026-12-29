# Reservoir-to-Facility Screening Agent

Coordinates early-stage, end-to-end screening of how a reservoir fluid flows from
the reservoir to the facility and how that develops over time. It chains:

1. `reservoir-depletion-screening` — reservoir pressure and gas/oil/water
   production versus time.
2. `production-network-routing` — well inflow (productivity index), manifold
   routing, and flowline/riser pressure drop to a platform arrival pressure.
3. `subsea-layout-geometry` and `step-out-screening` — optional layout and
   tie-back distance confirmation.

The result is a time-development picture of how falling reservoir pressure erodes
the arrival-pressure margin at the host.

When a well/template/route choice changes back-pressure or host-capacity
constraints, this agent is the production-side handoff from
`subsea-equipment-placement-agent`: it preserves a stable candidate ID and one
evidence-basis identity, reproduces the frozen baseline, then uses
`neqsim-reservoir-surface-coupling` for candidate-specific simulator runs.
Failed or non-converged runs remain visible but are excluded from comparisons.

This agent performs concept screening only. It does not replace reservoir
simulation, well/IPR design, multiphase hydraulics, or flow-assurance design.
A qualified human review is always required (`human_review_required: true`).

## Files

- `AGENT.md` — full agent definition, workflow, assumptions, and limitations.
- `agent.yaml` — catalog metadata.
- `examples/` — a worked screening checklist.
- `prompts/example-prompts.md` — example prompts.
- `tests/README.md` — how to exercise the agent.

## Validated NeqSim Path

For design-grade work use NeqSim `SimpleReservoir` (`runTransient`),
`PipeBeggsAndBrills`, and the NeqSim MCP `runReservoir` / `runPipeline` /
`runProcess` / `runFlowAssurance` tools, or the enterprise
`well-production-routing-agent`.

## License

Apache-2.0.

## Reproduce the dry gas screen

Install the public reservoir depletion and production network routing skills
from the same community-skills checkout (routing v2.0.0 or later). From this
agent's directory run `python examples/reservoir_to_host_example.py`.
For the five-rate plot install Matplotlib and run
`python examples/reservoir_to_host_planning.py`.

Both scripts assume a synthetic 1.5 bar/km gradient at 8 million Sm3/day on
the same standard gas basis as the wells. The two wells share a drawdown.
At the base target the first year ends at 267.88 bara reservoir pressure.
Subtract 42.105 bar drawdown, 40 bar tubing loss, 12 bar flowline loss and
20 bar riser loss to get 153.775 bara at the host. The first annual check
below 90 bara occurs in year 3 at 89.535 bara. Only the first two complete
years count toward the 5.84 billion Sm3 screening window.

The depletion schedule continues for comparison after a failed check.
Cumulative volume includes the last partial year of production. The rate
at that year's end is zero. This one-way screen cannot predict actual
constrained delivery or size a booster.
