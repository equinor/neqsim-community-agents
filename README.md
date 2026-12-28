# NeqSim Community Agents

> 🚀 **New here? Start with the [Installation Guide — Agentic AI with NeqSim (Community)](docs/installation-guide.md)** — clone NeqSim, install the `neqsim` CLI, and install the community agents into VS Code.

NeqSim Community Agents is the public open-source repository for community-developed AI agents built on [NeqSim](https://github.com/equinor/neqsim) and [NeqSim Community Skills](https://github.com/equinor/neqsim-community-skills).

The repository provides reusable, transparent, and reproducible engineering agents for process engineering, thermodynamics, flow assurance, field development, energy systems, and sustainability applications.

**Energy for people. Progress for society.**

## What This Repository Contains

Agents in this repository combine:

- NeqSim calculations
- Community skills
- Engineering workflows
- Documentation
- Examples
- Tests
- Human review and validation

The goal is to create a shared ecosystem of engineering-focused agents that assist engineers, researchers, students, and industry professionals while keeping assumptions, inputs, limitations, and validation steps visible.

Agents support engineering work. They never replace engineering judgement, qualified review, project procedures, regulatory requirements, or operational decision making.

## Relationship to NeqSim

[equinor/neqsim: NeqSim is a library for calculation of fluid behavior, phase equilibrium and process simulation](https://github.com/equinor/neqsim).

Community agents are designed to make NeqSim-based workflows easier to discover, document, reproduce, and review. An agent may recommend NeqSim calculations, generate example scripts, organize engineering checks, or help explain assumptions. Any generated NeqSim workflow must still be verified by a qualified user before engineering or operational use.

Future versions of this repository may publish agent catalog entries that can be installed into the main NeqSim ecosystem.

## Relationship to NeqSim Community Skills

The [onshore pipeline design agent](agents/onshore-pipeline-design-agent/AGENT.md) coordinates
survey evidence, native route-design scenarios and specialist handoffs for all six groups in the
onshore implementation campaign. It verifies runtime availability and preserves source factors,
the corrected 17/7/5/3 hydrotest regression, failed checks and review-required results.

[NeqSim Community Skills](https://github.com/equinor/neqsim-community-skills) contains reusable skill definitions such as fluid quality checks, hydrate screening, and separator modelling.

Agents use those skills as building blocks. Skills describe focused capabilities; agents combine one or more skills into complete engineering workflows with inputs, outputs, examples, validation checklists, and review expectations.

Machine-readable agent metadata uses canonical community skill IDs such as
`neqsim-fluid-quality-check`. Older shorthand names such as
`fluid-quality-check` may still appear in prose, but catalog entries and
`agent.yaml` files should use the canonical ID so runtimes do not need implicit
alias rules.

Recent community-skill integration uses optional context skills, so existing
screening workflows keep their required prerequisites:

| Capability | Agent entry points |
| --- | --- |
| Open fishing, environmental, wind, grid and crossing constraints | [Seabed protection](agents/seabed-protection-agent/AGENT.md), [equipment placement](agents/subsea-equipment-placement-agent/AGENT.md), [SURF layout](agents/surf-layout-design-agent/AGENT.md), [export tie-in](agents/export-tie-in-concept-agent/AGENT.md) |
| Original mineral-buffer H2S versus waterflood souring | [Reservoir souring](agents/reservoir-souring-agent/AGENT.md) |
| H2S expected in the gas of a prospect or discovery before production, with range and sour-service screen | [Reservoir H2S](agents/reservoir-h2s-agent/AGENT.md) |
| Mercury expected in the gas of a prospect or discovery, with range and mineral limits | [Reservoir mercury](agents/reservoir-mercury-agent/AGENT.md) |
| Forward-only separator tests and shared stage P/T fitting | [PVT](agents/pvt-agent/AGENT.md) |
| Pedersen or Whitson assay characterization, contamination QC and fluid reports | [Fluid characterization](agents/fluid-characterization-agent/AGENT.md) |
| Mixture-only incompatibility of two commingled fluids (asphaltene by dilution and blend onset pressure from a measured host onset, gas breakout, blend hydrate) | [Fluid commingling](agents/fluid-commingling-agent/AGENT.md), [tie-in screening](agents/tie-in-screening-agent/AGENT.md) |
| Internal CO2 corrosion along a flowline, corrosion allowance, carbon steel or CRA, top-of-line, glycol and sour regime | [Piping integrity](agents/piping-integrity-agent/AGENT.md) |
| CO2 (CCS) chain: single-phase and water margins, impurities, dry ice on blowdown, bottom-hole vs fracture pressure | [CCS transport](agents/ccs-transport-agent/AGENT.md) |
| MEG injection rate, regeneration duty, salt build-up and reclaimer slipstream | [Hydrate screening](agents/hydrate-screening-agent/AGENT.md), [tie-in screening](agents/tie-in-screening-agent/AGENT.md) |
| Where a host limit binds and the maximum tie-in rate, from tens of NeqSim runs | [Surrogate study](agents/surrogate-study-agent/AGENT.md), [tie-in screening](agents/tie-in-screening-agent/AGENT.md) |
| Raw well-test calibration, held-out acceptance and consistent volume bases | [VFP lift curves](agents/vfp-lift-curve-agent/AGENT.md), [production optimization](agents/production-optimization-agent/AGENT.md) |

The [reservoir simulator workflow](agents/reservoir-simulator-agent/AGENT.md)
also carries the updated downstream case-acceptance gates for facility limits,
shut wells, scenario robustness and simulator-verified surrogate proposals.
See the generated [agent-to-skill map](docs/AGENT_SKILL_MAP.md) for all mappings.

Current skill mappings used by the example agents:

| Legacy shorthand | Community skill catalog ID |
| --- | --- |
| `fluid-quality-check` | `neqsim-fluid-quality-check` |
| `hydrate-screening` | `neqsim-hydrate-screening` |
| `separator-modelling` | `neqsim-separator-modelling` |
| `relief-load-screening` | `neqsim-relief-load-screening` |
| `depressurization-screening` | `neqsim-depressurization-screening` |
| `line-velocity-check` | `neqsim-line-velocity-check` |
| `compressor-operating-window-check` | `neqsim-compressor-operating-window-check` |
| `dynamic-process-preparation` | `neqsim-dynamic-process-preparation` |
| `dynamic-instrument-controller-setup` | `neqsim-dynamic-instrument-controller-setup` |
| `hydrate-margin-check` | `neqsim-hydrate-margin-check` |
| `wax-margin-check` | `neqsim-wax-margin-check` |

## What Is An Engineering Agent?

An engineering agent is a documented workflow that can help an engineer perform a bounded task. It may collect inputs, check data quality, invoke skills, propose NeqSim examples, prepare screening reports, and list follow-up studies.

A good agent is:

- Transparent about assumptions and limitations
- Reproducible from documented inputs and steps
- Focused on assisting engineers
- Traceable to skills, examples, and tests
- Clear about when human review is required

## How Agents Work

Each agent has a standard directory layout:

```text
agent-name/
├── AGENT.md
├── agent.yaml
├── examples/
├── prompts/
├── tests/
└── README.md
```

`AGENT.md` is the human-readable agent specification. `agent.yaml` is the machine-readable metadata. The `examples/`, `prompts/`, and `tests/` directories keep usage examples, reusable prompt examples, and validation material close to the agent.

## Using an Agent in a Harness

A *harness* is any driver — a test, a script, a CLI, or the main NeqSim repo's task workflow — that loads an agent definition and runs its skills in order. An agent is mostly declarative: `agent.yaml` lists the `required_skills`, and each skill is an installable Python package. A harness reads that list, installs the matching skill packages, then calls them and assembles a reviewable summary.

1. Install the skill packages the agent declares. For the Flow Assurance Engineer Agent (`hydrate-margin-check`, `wax-margin-check`):

   ```bash
   python -m pip install -e ../neqsim-community-skills/skills/flow-assurance/neqsim-hydrate-margin-check
   python -m pip install -e ../neqsim-community-skills/skills/flow-assurance/neqsim-wax-margin-check
   ```

2. Drive the agent's skills from one harness:

   ```python
   # harness.py — runs a community agent's required skills, e.g. from the neqsim main repo
   import yaml
   from hydrate_margin_check import HydrateMarginModel

   # 1. Read the machine-readable agent contract.
   with open("agents/flow-assurance-engineer-agent/agent.yaml") as f:
       agent = yaml.safe_load(f)
   print("required skills:", agent["required_skills"])

   # 2. Invoke each skill with validated NeqSim-derived inputs.
   margin = HydrateMarginModel(min_margin=3.0).evaluate(
       operating_temperature=15.0,
       hydrate_equilibrium_temperature=8.0,
   )

   # 3. Assemble a review-ready summary that keeps assumptions visible.
   print("hydrate margin (C):", margin.hydrate_margin_c, margin.margin_warning)
   for note in margin.assumptions:
       print("assumption:", note)
   if agent.get("human_review_required"):
       print("Human review required before any engineering or operational use.")
   ```

The harness is the boundary where the agent's declared inputs, skills, assumptions, and review requirement become a runnable workflow. The agent definition stays transparent and reproducible; the harness only orchestrates the skills it names and surfaces their combined output for qualified human review.

### Automatic discovery via the Engineering Harness

This repository publishes a machine-readable catalog, [`community-agents.yaml`](community-agents.yaml), so a runtime can discover every agent and its `required_skills` without opening each `agent.yaml`. The [Engineering Harness](https://github.com/equinor/engineering-harness) lists this repo as a default plugin source and imports it with:

```powershell
engineering-harness plugins sync      # imports community agents (public, no token)
engineering-harness list agents       # shows the imported agents
```

Each catalog entry maps to a harness `Agent` (name, description, `allowed_skills` from `required_skills`, `allowed_tools: [neqsim]`, `requires_human_approval: true`, `trust: community`). Because the agents only declare skills that the harness also imports, a workflow launched from the main NeqSim repo can run them end to end. Runtimes should display the trust namespace, for example `community/pvt-agent`, when an enterprise or core agent has the same short name.

## Initial Example Agents

> 📖 **Looking for the full picture?** [docs/agent-catalog.md](docs/agent-catalog.md) describes agents grouped by discipline and the multi-agent workflows that chain them together — read it as documentation, no need to open individual agent files.

| Agent | Purpose | Required skills |
| --- | --- | --- |
| [Human Writing Agent](agents/human-writing-agent/README.md) | Edits engineering reports for an objective voice or reviews existing drafts without rewriting | `neqsim-final-report-writing-style`, `neqsim-prose-english`, `neqsim-standard-engineering-english` |
| [PVT Agent](agents/pvt-agent/README.md) | Fluid characterization, composition checks, phase behavior evaluation, and thermodynamic analysis | `neqsim-fluid-quality-check` |
| [Hydrate Screening Agent](agents/hydrate-screening-agent/README.md) | Preliminary hydrate risk assessment and MEG loop sizing | `neqsim-hydrate-screening`, `neqsim-meg-loop` |
| [Subsea Illustration Agent](agents/subsea-illustration-agent/README.md) | Deterministic 3D illustrations of a subsea development with design data and a quality verdict per picture | `neqsim-subsea-3d-illustration` |
| [Tie-In Screening Agent](agents/tie-in-screening-agent/README.md) | Early-stage screening of tie-in opportunities | `neqsim-fluid-quality-check`, `neqsim-hydrate-screening`, `neqsim-separator-modelling` |
| [Fluid Commingling Agent](agents/fluid-commingling-agent/README.md) | NeqSim blend sweep of two commingled fluids: worst blend ratio for asphaltene, gas breakout, hydrate and sour gas | `neqsim-fluid-commingling-compatibility`, `neqsim-produced-water-scale-screening`, `neqsim-fluid-quality-check` |
| [CCS Transport Agent](agents/ccs-transport-agent/README.md) | CO2 pipeline-to-injector chain: margins, impurities, dry ice, bottom-hole vs fracture; names the binding link | `neqsim-ccs-transport-chain` |
| [Surrogate Study Agent](agents/surrogate-study-agent/README.md) | Active-learning surrogate of a NeqSim flowsheet: limit boundary, maximum tie-in rate, Monte Carlo with tens of NeqSim runs | `neqsim-active-learning-surrogate`, `neqsim-uncertainty-quantification` |
| [Process Screening Agent](agents/process-screening-agent/README.md) | High-level process engineering screening studies | `neqsim-separator-modelling` |
| [Process Safety Agent](agents/process-safety-agent/README.md) | Early-stage fire-case relief load and depressurization screening | `neqsim-relief-load-screening`, `neqsim-depressurization-screening` |
| [Flare-Helideck Dispersion Agent](agents/flare-helideck-dispersion-agent/README.md) | Draft coordinator: unignited flare gas to a helideck and flight paths, conditional exceedance, review, figures and CFD hand-off | `neqsim-flare-helideck-dispersion`, `neqsim-weather-data`, `neqsim-psv-orifice-screening` |
| [Process Safety Study Agent](agents/process-safety-study-agent/README.md) | Vendor-neutral coordinator for a full process safety study: evidence gates, HAZID/HAZOP preparation, relief and flare, OLGA and CFD verification, SIL, QRA | `neqsim-process-safety-study` |
| [Engineering 3D Illustration Agent](agents/engineering-3d-illustration-agent/README.md) | 3D figures of vessels, pipelines, layouts and process areas with their calculated results, using PyVista, CadQuery, OpenSCAD and Blender; figures of solved OpenFOAM cases | `neqsim-engineering-3d-illustration` |
| [Process Plant 3D Design Agent](agents/process-plant-3d-design-agent/README.md) | Detailed, modular 3D concept design from a NeqSim process model | `neqsim-process-plant-3d-design` |
| [Process Engineer Agent](agents/process-engineer-agent/README.md) | Early-stage screening of unit operations against line-velocity and compressor operating-window guidelines | `neqsim-line-velocity-check`, `neqsim-compressor-operating-window-check` |
| [Labyrinth Seal Study Agent](agents/labyrinth-seal-study-agent/README.md) | Compare compressor labyrinth leakage methods, trace choking and reconcile seal-gas meter data | `neqsim-labyrinth-seal-study` |
| [Noise Assessment Agent](agents/noise-assessment-agent/README.md) | Standards-based gas-valve noise assessment from current measurements or process data, with detailed IEC prediction and separate AIV routing | `neqsim-noise-screening`, `neqsim-acoustic-induced-vibration-screening` |
| [Dynamic Process Preparation Agent](agents/dynamic-process-preparation-agent/README.md) | Prepares NeqSim process systems and process models for dynamic calculations | `neqsim-dynamic-process-preparation` |
| [Dynamic Instrument Controller Agent](agents/dynamic-instrument-controller-agent/README.md) | Adds NeqSim transmitters and PID-style controllers for dynamic simulations | `neqsim-dynamic-instrument-controller-setup` |
| [Flow Assurance Engineer Agent](agents/flow-assurance-engineer-agent/README.md) | Early-stage screening of operating points against hydrate-margin and wax-margin guidelines | `neqsim-hydrate-margin-check`, `neqsim-wax-margin-check` |
| [Flow Assurance Study Agent](agents/flow-assurance-study-agent/README.md) | Coordinates a source-traceable flow-assurance study across existing NeqSim and OLGA specialists | None; pure coordinator with optional validation context skills |

## How To Create A New Agent

1. Copy [templates/agent-template](templates/agent-template/) into `agents/<agent-name>/`.
2. Update `AGENT.md` and `agent.yaml` with the agent purpose, required skills, domains, inputs, outputs, assumptions, limitations, and review requirements.
3. Add realistic public examples in `examples/`.
4. Add example prompts in `prompts/`.
5. Add tests or validation notes in `tests/`.
6. Run the repository structure tests.
7. Open a pull request using the contribution checklist.

## How To Contribute

Not sure which repository a contribution belongs in? See the NeqSim [Enterprise Agent and Skill Repositories guide](https://github.com/equinor/neqsim/blob/master/docs/integration/enterprise_agent_skill_repos.md).

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution requirements, required files, documentation expectations, testing expectations, review checklist, and open-source requirements.

Contributions should use public information only. Do not include proprietary field data, confidential design methods, vendor-confidential information, private operational procedures, credentials, or personal data.

Company-specific agents belong in private enterprise repositories instead of this public community repository. See the main NeqSim [Enterprise Agent and Skill Repositories](https://github.com/equinor/neqsim/blob/master/docs/integration/enterprise_agent_skill_repos.md) guide for the setup and install/discovery workflow.

## Governance Principles

This repository follows these principles:

- Open, public, and reusable documentation
- Human review for engineering decisions
- Versioned agent metadata
- Transparent assumptions and limitations
- Reproducible examples and validation checks
- Clear deprecation of outdated agents

See [docs/governance.md](docs/governance.md) and [docs/safety-guidelines.md](docs/safety-guidelines.md) for details. Agents that deliver pictures follow [docs/illustration-guidelines.md](docs/illustration-guidelines.md).

## Testing

For development, use Python 3.11 or newer and uv to run the repository tests:

```bash
uv sync --locked
uv run pytest tests/
```

The tests validate agent files, metadata, documentation and examples. Agent
users do not need uv.

## License

This project is licensed under the Apache License 2.0. See [LICENSE](LICENSE.md).
