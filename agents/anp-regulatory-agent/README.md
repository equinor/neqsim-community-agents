# anp-regulatory-agent

Knows the Brazilian ANP rules and screens natural gas against the ANP gas specification
(Resolucao ANP 16/2008, revised by Resolucao ANP 982/2025) per region, with margins and
process levers to test in NeqSim. It is the regulatory front end of an off-spec gas
advisor and always states which rules are verified and which must be checked before use.

- Definition: [AGENT.md](AGENT.md) · manifest: [agent.yaml](agent.yaml)
- Skills:
  - [neqsim-anp-natural-gas-specification](https://github.com/equinor/neqsim-community-skills/tree/main/skills/process/neqsim-anp-natural-gas-specification)
  - [neqsim-anp-regulatory-framework](https://github.com/equinor/neqsim-community-skills/tree/main/skills/process/neqsim-anp-regulatory-framework)
- Examples: [examples/off-spec-gas-checklist.md](examples/off-spec-gas-checklist.md)
- Prompts: [prompts/example-prompts.md](prompts/example-prompts.md)

This agent does not replace the published ANP resolutions, a certificate of conformity, the
environmental authority or legal advice. Human review is required.
