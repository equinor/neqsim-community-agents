# Compressor labyrinth seal study

Use `labyrinth-seal-study-agent` to compare leakage methods and reconcile
a steady measurement at a specified seal end. Start with the
[worked methane example](examples/standstill.md) and adapt the
[prompt](prompts/reconcile.md) to the available evidence.

The [agent](AGENT.md) requires the community skill
`neqsim-labyrinth-seal-study`. A compatible NeqSim runtime is needed for
rates. Input validation remains useful without it. Review the
[acceptance cases](tests/acceptance.md) before relying on a new runtime.

This screening workflow requires qualified human review and does not replace
manufacturer data or a seal-system design study.
