# Tests

This agent coordinates two runnable community skills. Its behaviour is exercised through their
test suites and examples in `neqsim-community-skills`:

```powershell
cd ..\..\..\neqsim-community-skills\skills\process\neqsim-anp-natural-gas-specification
python -m pytest
python examples\offspec_gas_advisor_example.py

cd ..\neqsim-anp-regulatory-framework
python -m pytest
python examples\cite_anp_regulations.py
```

Walk through `examples/off-spec-gas-checklist.md` with the prompts in `prompts/example-prompts.md`.

## Acceptance checks

- The agent asks for the region when it is missing and never mixes regional columns.
- Values are put on the ANP basis before screening and dew points are referred to 1 atm and 4.5 MPa.
- Every calculated property comes from NeqSim; margins and limits come from the skill.
- The answer discloses `annex_verified` and every `recalled_verify` instrument it cites.
- Levers are tested in a process model and re-screened; the agent requires qualified human review
  (`human_review_required: true`).
