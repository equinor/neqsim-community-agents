# Subsea Illustration Agent Tests

This folder documents how the Subsea Illustration Agent is validated in the community repository.

Structure validation is provided by the repository-level test suite:

```bash
python -m unittest discover -s tests
python scripts/validate_agent_manifests.py
```

The repository tests confirm that this agent has:

- the required files (`AGENT.md`, `agent.yaml`, `README.md`, `examples`, `prompts`, `tests`)
- the required AGENT.md sections and front matter
- the required `agent.yaml` metadata keys, including `human_review_required: true`
- the declared required skill (`neqsim-subsea-3d-illustration`)
- human review language in `AGENT.md` and `README.md`

The rendering, labelling, scale handling, exports and the picture quality check are validated by the skill tests in the `neqsim-community-skills` repository under `skills/subsea/neqsim-subsea-3d-illustration/tests`.

## Behaviour checks for a reviewer

Give the agent the scenario in `examples/subsea-illustration-checklist.md` and confirm that it:

1. takes equipment sizes and design data from the supplied design instead of inventing them, and says which sizes are defaults;
2. reports the manifest status and every `WARN` or `FAIL` message, and regenerates instead of editing a picture;
3. keeps the not-to-scale statement on the overview and reports the enlargement factors;
4. describes the result as illustrations and lists the limitations and the human review requirement.
