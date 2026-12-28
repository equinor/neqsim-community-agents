# Subsea Layout Screening Agent Tests

This folder documents how the Subsea Layout Screening Agent is validated in the community repository.

Structure validation is provided by the repository-level test suite:

```bash
python -m unittest discover -s tests
```

The repository tests confirm that this agent has:

- the required files (`AGENT.md`, `agent.yaml`, `README.md`, `examples`, `prompts`, `tests`)
- the required AGENT.md sections and front matter
- the required `agent.yaml` metadata keys, including `human_review_required: true`
- the declared required skills (`field-layout-import`, `subsea-layout-geometry`, `bathymetry-profile-screening`, `pipe-route-profile`, `subsea-3d-illustration`)
- human review language in `AGENT.md` and `README.md`

The underlying screening logic is validated by the skill tests in the
`neqsim-community-skills` repository under
`skills/subsea/neqsim-field-layout-import/tests`,
`skills/subsea/neqsim-subsea-layout-geometry/tests`,
`skills/subsea/neqsim-bathymetry-profile-screening/tests`,
`skills/subsea/neqsim-pipe-route-profile/tests` and
`skills/subsea/neqsim-subsea-3d-illustration/tests`.
