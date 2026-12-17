---
name: concept-selection-agent
description: Coordinates early-stage concept-selection screening for a field-development opportunity, chaining resource classification, CAPEX/OPEX, asset-value (NPV), energy/emissions, and step-out screening into a comparable concept summary before a validated study.
version: 0.2.0
agent_type: community-agent
required_skills:
- neqsim-resource-classification-screening
- neqsim-capex-opex-screening
- neqsim-asset-value-npv-screening
- neqsim-energy-emissions-screening
- neqsim-step-out-screening
- neqsim-ageing-life-extension-screening
context_skills:
- neqsim-subsea-3d-illustration
- neqsim-prose-english
coordinated_agents:
- subsea-illustration-agent
inbound_handoffs:
- agent: concept-longlist-shortlist-agent
  schema: concept_short_list.v1
  purpose: Screened short list with an owner-proposed reference case, decision matrix, weight crossovers and open questions, to be compared in depth.
---

# Purpose

This agent coordinates public, screening-level concept-selection studies. It helps
an engineer compare a small set of development concepts (for example tieback versus
standalone) on a consistent basis — resource class, cost picture, discounted value,
energy and emissions, and tie-back step-out — to support an early concept-screening
discussion. It uses public, educational screening methods and recommends validated
NeqSim field-development and economics studies for any quantitative decision.

# When to Use

- Early concept-screening discussions before a detailed field-development study.
- Comparing two or three concepts on a consistent, public screening basis.
- Framing the resource, cost, value, emissions, and step-out drivers for a later
  validated study.
- Teaching or demonstrating concept-selection screening on a public example.

When the concepts are not yet chosen, run `concept-longlist-shortlist-agent`
first: it generates and screens the long list and hands over a short list with a
reference case, a decision matrix, and open questions.

# Inputs

- Opportunity description (resource volume estimate and maturity stage; concept
  options to compare; state units).
- Per-concept cost drivers (indicative CAPEX/OPEX assumptions).
- Economic basis (price assumption, discount rate, field life; currency).
- Step-out / tie-back distance for tieback concepts.
- Public or synthetic fluid and production context (mole fractions, normalized).

# Outputs

- A consistent concept-comparison summary across resource, cost, value, emissions,
  and step-out screening.
- A screening-level ranking of the concepts with rationale.
- Key sensitivities and decision drivers.
- Assumptions, limitations, and explicit human-review requirements.
- A recommendation to run validated NeqSim field-development and economics studies.
- A 3D overview of each subsea concept when layouts are supplied, so the concepts can be compared visually.

# Workflow

1. Restate the opportunity, concept options, and economic basis. When the options
   come from `concept-longlist-shortlist-agent`, keep its reference case and carry
   its open questions forward.
1a. Use `ageing-life-extension-screening` to establish the technical life basis
   of any existing host or reused infrastructure (design life, economic cut-off,
   programme validity, cessation year, life-limiting populations such as risers,
   moorings, pipelines, obsolescence). Cap the field life used in value and
   emissions screening at the usable host tail; list missing items as data gaps.
2. Use `resource-classification-screening` to place the resource on a public
   classification basis.
3. Use `capex-opex-screening` to build an indicative cost picture per concept.
4. Use `asset-value-npv-screening` to screen discounted value per concept.
5. Use `energy-emissions-screening` to screen energy use and CO2-equivalent
   emissions per concept.
6. Use `step-out-screening` to screen tie-back distance for tieback concepts.
7. Assemble a consistent comparison and produce a screening-level ranking.
8. Document assumptions, limitations, and human-review requirements.
9. Recommend validated NeqSim field-development and economics studies.
10. When concept layouts are supplied, hand them to the `subsea-illustration-agent` (skill `subsea-3d-illustration`) for one comparable 3D overview per concept, with the same view and the not-to-scale caption on each.

# Required Skills

- `asset-value-npv-screening` mapped to community catalog ID
  `neqsim-asset-value-npv-screening`.
- `capex-opex-screening` mapped to community catalog ID `neqsim-capex-opex-screening`.
- `energy-emissions-screening` mapped to community catalog ID
  `neqsim-energy-emissions-screening`.
- `resource-classification-screening` mapped to community catalog ID
  `neqsim-resource-classification-screening`.
- `step-out-screening` mapped to community catalog ID `neqsim-step-out-screening`.
- `ageing-life-extension-screening` mapped to community catalog ID
  `neqsim-ageing-life-extension-screening`.

Context skills, used when relevant:

- `subsea-3d-illustration` mapped to community catalog ID `neqsim-subsea-3d-illustration`, to show each subsea concept on a comparable 3D field overview. Follow `docs/illustration-guidelines.md`.

# Example Usage

```text
Use the Concept Selection Agent to compare, on a public synthetic gas
opportunity, a subsea tieback against a standalone platform on resource class,
indicative CAPEX/OPEX, discounted value, emissions, and step-out distance. Produce
a screening ranking. Include assumptions, limitations, and human review requirements.
```

# Assumptions

- Inputs are public or synthetic; no confidential field data is used.
- Screening uses simplified public methods, not rigorous evaluation.
- Cost, price, and emissions figures are indicative placeholders.
- Resource and production context is representative and normalized.

# Limitations

- This agent performs screening only and does not replace validated NeqSim
  field-development, economics, or emissions studies or engineering judgement.
- It does not produce investment decisions or sanctioned cost estimates.
- Rankings are indicative and sensitive to the assumed basis.
- Results must be confirmed by a qualified engineer before use.

# Validation Checklist

- [ ] Concept options and economic basis are stated.
- [ ] The field life is consistent with the technical life basis of any reused
      host or infrastructure (horizons, limiters, usable tail, and sources read
      or not read are stated).
- [ ] Each concept is screened on the same resource, cost, value, emissions, and
      step-out basis.
- [ ] Composition (where used) sums to 1.0 and uses valid component names.
- [ ] A screening-level ranking with rationale is produced.
- [ ] Assumptions and limitations are documented.
- [ ] Human review requirement is stated.
- [ ] Validated NeqSim field-development and economics studies are recommended.

# Related NeqSim Functionality

The downstream validated workflow uses NeqSim field-development and economics
classes: `neqsim.process.fielddevelopment` concept-screening and field-development
workflows, `neqsim.process.util.fielddevelopment` production profiles and the
discounted-cash-flow calculator, and the emissions/energy roll-up utilities. The
required screening skills ultimately drive these workflows. This agent only frames
and screens; it does not itself run these calculations.

# References

- NeqSim: https://github.com/equinor/neqsim
- NeqSim Community Skills: https://github.com/equinor/neqsim-community-skills
