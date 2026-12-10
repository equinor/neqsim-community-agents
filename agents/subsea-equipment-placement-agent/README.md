# Subsea Equipment Placement Agent

Decides where subsea equipment goes and defends the choice: screens and ranks sites for drill centres, templates, manifolds, PLETs and tie-in points, and screens the connecting routes, against hosts and safety zones, existing lines and crossings, seabed slope and depth, fishing exposure, installation constraints and well reach.

Every limit carries a value, unit, source and basis; an assumed or missing limit gives `NEEDS_REVIEW`, never `PASS`. The agent is the siting counterpart of `surf-layout-design-agent` and `subsea-layout-screening-agent`.

## Skills

| Skill | Role |
| --- | --- |
| `neqsim-subsea-equipment-placement` | site and route screening, ranking, siting checklist, standards map |
| `neqsim-subsea-layout-geometry` | step-out and distance measures on the chosen layout |
| `neqsim-pipe-route-profile` | elevation profile for each route |
| `neqsim-bathymetry-profile-screening` | processes the bathymetry grid used for slope and depth |
| `neqsim-reservoir-surface-coupling` | candidate-specific reservoir/NeqSim network fixed-point runs when placement changes back-pressure or host constraints |

## Scope

Concept screening only. No geohazard interpretation, foundation or structural design, installation analysis, anti-collision or probabilistic fishing-impact work. Human review is always required.

For coupled well/template decisions, the coordinator preserves a stable candidate ID and one evidence-basis identity from
well trajectory through template/slot and route to the reservoir/network run. It reproduces the baseline before ranking
candidates, retains failed attempts while excluding them from results, and keeps missing CRS/datum/survey evidence as a
local-frame review gap rather than a fabricated precise location. See `AGENT.md` for the executable handoff sequence.
