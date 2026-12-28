# Fluid Characterization Agent Tests

Repository-level tests validate that this agent includes the required files,
metadata fields, documentation sections, examples, and prompts, and that every
`required_skills` entry resolves to a published community skill.

Exercise the laboratory prompts against a synthetic study. Check that the
characterization audit names the selected split, that no validation experiment
is fitted and that a missing contaminant blank yields a QC-only disposition.
For Whitson remove gamma shape and verify rejection, not Pedersen substitution.
