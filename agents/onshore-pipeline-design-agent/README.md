# Onshore pipeline design agent

This public coordinator organizes a source-labelled onshore route study through the community
onshore workflow and native NeqSim calculations. It covers all six groups in
[core campaign 6170](https://github.com/equinor/neqsim/issues/6170): class location, hydrotest,
buried restraint, B31 design, fracture and route checks. It contains no engineering formulas.

Read [AGENT.md](AGENT.md), the [synthetic study specification](examples/synthetic-route-study.md),
[example prompts](prompts/example-prompts.md) and [validation notes](tests/README.md).
The active runtime must contain each requested API before execution; pending source does not
establish availability. Keep pass/fail, blocked inputs/runtime, numerical failures and referrals
distinct. All engineering conclusions require human review. The agent does not replace qualified
engineering judgement or issue a design approval.
