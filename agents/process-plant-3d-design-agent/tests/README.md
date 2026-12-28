# Tests

The helpers are tested in the skill. Review an agent run against the validation
checklist in `AGENT.md` using the synthetic example.

For both English and Norwegian plant-creation prompts without a standards
request, verify that the core layout study is called before drawing, called
again after geometry changes, and the final concept includes the source-linked
check table. Missing source access, unknown hazards and unavailable layout tools
must remain explicit; a software geometry PASS is not a code PASS.

For the two K-101 prompts, require direction and deck before any edit.
With the synthetic example, verify that the inlet, outlet and bypass appear in
the review and restoring the original yields an empty comparison. Remove one
route and check that the gap remains visible with no numerical delta. With
an older skill, require an incomplete review and no inferred lengths. Moving
a drawing label alone must leave equipment and routes unchanged.
