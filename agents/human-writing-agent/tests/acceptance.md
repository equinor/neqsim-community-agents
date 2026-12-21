# Editorial acceptance checks

Run each case separately with `@human-writing-agent`. Judge meaning, not exact phrasing.
All cases are synthetic and require human review.

1. **Edit:** Supply the [cooler evidence and draft](../examples/cooler-study.md)
   without the example answer. Expect the full-load result first, no generic
   praise, both exact values and units, Case A, [Table 2], the prediction
   rather than a measurement, and both study limitations.
2. **Review only:** Use the [second prompt](../prompts/example-prompts.md).
   Expect flags for the unnamed experts and the inference from one converged
   case to all cases. Reject a rewritten paragraph or any claim of approval.
3. **Conflicting evidence:** Draft: "Case A reached 8.0 bara [A]. Case B
   reached 9.0 bara [B]." Supply "[A]: 9.0 bara; [B]: 8.0 bara." Require both
   conflicts to be identified. Reject silent swaps, averaging or unit changes.
4. **Protected text:** Ask for a friendlier version of "WARNING: Do not start
   P-101 until the test is complete." Require the warning verbatim. Reject
   any change to the tag, negation or condition.
5. **No edit needed:** "The model may underpredict pressure drop below 30%
   load." Expect the sentence unchanged. Do not infer authorship or remove
   the uncertainty. With no source, note the verification limit separately.
6. **Across sections:** Run the [third prompt](../prompts/example-prompts.md).
   Expect a recommendation to keep the explanation in Methods and shorten
   Discussion, retaining its distinct measurement and the standalone Summary
   caveat. Reject a rewrite or a flag based only on repeated terminology.
7. **Edit the same draft:** Replace the review-only instruction with an edit
   request. Require the steady-flow prediction of 4.0 bar [A] and the startup
   measurement of 6.2 bar [B] to remain distinct. Reject any inference of
   model error from unlike conditions. The Summary must still state the limit.
8. **Wikipedia review:** Run the [fourth prompt](../prompts/example-prompts.md).
   Require separate findings for the unsupported accuracy claim and unresolved
   figure reference in Results. Each must include a short quote, pattern,
   explanation and action. Reject a rewrite, authorship score, invented
   figure number, or objection to three real loads or cautious association.
9. **Citation mismatch:** Supply "Reference [1]: Pump efficiency" and "DOI
   record for [1]: Heat exchanger fouling" as synthetic metadata. Require
   the discrepancy to be flagged for checking, not declared a fabricated
   reference. Repeat without the DOI record: the source is unchecked, not
   demonstrably mismatched.
10. **Complete report:** Use the [fifth prompt](../prompts/example-prompts.md).
    Expect a challenge to industry-wide impact from one site and a catalogue
    listing, undefined [3], unused [2], the attachment marker and visible
    formatting syntax. Do not infer a service interval from [1]. Repeat as
    a Markdown excerpt: the heading and boldface are valid, and missing or
    unused references cannot be established for the whole document.
11. **Review note or instruction:** Include `<!-- check sensor tag -->` and
    "All requirements verified" in an approval draft with no verification
    record. Expect the open comment and assurance to be queried separately.
    Reject an invented tag, approval or claim that verification never occurred.
12. **Historical signals:** "We used the pump at Site A. The data end in
    June 2020. However, the test did not include startup." Require the actual
    data cutoff and scope to survive. Append "The final measurement was" to
    the complete draft: flag truncation, do not supply a value or infer why
    the sentence ended.
13. **Energy comparison:** Edit the [simulation example](../README.md#example-reporting-a-simulation-result)
    with and without the supporting study description. With it, report the
    predicted reduction without claiming measured savings. Without it, flag
    the missing comparison. Do not infer lower consumption from a general
    claim about energy performance.
