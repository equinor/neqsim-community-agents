# Human Writing Agent

Use `@human-writing-agent` to make English reports, technical notes, emails,
presentations, executive summaries and documentation easier to read.
Paste the draft, name the reader and include any evidence
you want checked. The editor returns a proposed revision, not a new study.

```text
@human-writing-agent Edit for the project lead:
It is important to note that the model predicted a 4.0 bar pressure drop
at full load [Case B]. Part-load operation was not assessed.
```

> At full load, the model predicted a pressure drop of 4.0 bar [Case B].
> Part-load operation was not assessed.

For longer drafts, the editor checks for repeated reasoning across sections.
It suggests where to explain a point once and where to keep new evidence or
a necessary qualification. It preserves consistent terminology, mandatory
warnings and the context readers need in a standalone summary.

```text
@human-writing-agent Review only. Show me which sections repeat the same
argument, where to keep it and what evidence each passage adds.
```

## Professional report voice

Engineering reports default to an objective voice. The editor puts the
finding first, keeps its source clear and checks the revised sections
together before returning them. It does not ban personal pronouns.

**Draft:** We simulated two compression ratios. We found that the model
predicted a discharge temperature of 125 degC at the lower ratio and
148 degC at the higher ratio. We did not assess part-load operation.

**Edit:** The model predicted a discharge temperature of 125 degC at the
lower compression ratio and 148 degC at the higher ratio. Part-load
operation was not assessed.

In an email, "I will send the test results by Friday" should stay personal.
In a paper, follow the journal's conventions for describing the authors'
contribution. You can supply a short style sample from the same kind of
document. Its details do not become evidence for the draft.

The [document voice rules](AGENT.md#document-voice) draw on
[Humanizer](https://github.com/blader/humanizer) for matching the audience
and checking the edit itself. No external skill installation is needed.

## Example: reporting a simulation result

In this synthetic study, the model compares two operating strategies at the
same production rate. It predicts that the proposed strategy uses less energy
than the current one.

**Before:**

> The simulation results clearly demonstrate the significant potential of the
> proposed optimization strategy to enhance overall operational efficiency and
> contribute to improved energy performance.

**After:**

> The simulation predicts lower energy consumption with the proposed operating strategy.

The edit names the result and keeps it a prediction. Without the comparison,
the editor should ask which measure improved rather than assume that energy
consumption fell.

## How the agent uses Wikipedia's Signs of AI writing

[WikiProject AI Cleanup's guide](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
describes patterns, not proof of authorship. Ask `@human-writing-agent Check
for AI signs` for a review without a rewrite. The agent points to the passage,
names the pattern and explains what to check or change.

| Example from a synthetic draft | What the editor should notice |
| --- | --- |
| "The solver converged, confirming the accuracy of the model." | **Superficial analysis.** Convergence alone does not establish accuracy. Ask for a comparison with independent data. |
| "Experts agree" followed by one case study | **Vague attribution.** Report what the study found. One study cannot establish consensus. |
| "The change was associated with higher pressure." | **Possible vague connection.** Keep this wording if only an association was observed. Do not imply causation. |
| "The temperatures were 5, 15 and 25 degC." | **Not rhetorical padding.** Three real test conditions belong in the report. |
| "See Figure X." | **Placeholder.** Flag the missing reference in a final report. Do not invent a figure number. |
| "The pump serves as a crucial enabler of fluid transfer." | **Indirect wording.** If the draft identifies the fluid, name what the pump moves. Keep technical functions that matter. |
| A raw `## Results` in a Word heading | **Format mismatch.** Check how it renders. The same heading is valid Markdown. |
| "The test log does not list the flow rate." | **Legitimate limitation.** Do not turn a gap in one log into a claim that nobody measured flow. |

The [full checklist](AGENT.md#wikipedia-checks-for-engineering-drafts) works
offline. For a full audit, supply the complete document and source records.
The editor distinguishes what it could inspect from what it could not.
The examples are synthetic; editing does not replace qualified human review.

See the [workflow and required skills](AGENT.md), [worked example](examples/cooler-study.md),
[prompts](prompts/example-prompts.md) and [acceptance checks](tests/acceptance.md).

## Source coverage

These are original engineering checks informed by Wikipedia contributors'
[Signs of AI writing](https://en.wikipedia.org/w/index.php?oldid=1392632034)
and its [Style](https://en.wikipedia.org/w/index.php?oldid=1385890225) and
[Markup](https://en.wikipedia.org/w/index.php?oldid=1390674660) supplements.
The links below pin the reviewed revisions. Numbers count headings, including
subheadings, in reading order on each page. They show coverage, not a score.

| Guide headings | What the agent does |
| --- | --- |
| [1-3: Detection caveats](https://en.wikipedia.org/w/index.php?oldid=1392632034#Caveats) | [False positives](AGENT.md#older-patterns-and-false-positives): no detector scores or guesses about authorship. |
| [4-14: Content](https://en.wikipedia.org/w/index.php?oldid=1392632034#Content) | [Evidence](AGENT.md#evidence-and-interpretation): test claims of significance, influence, recognition and consensus against results, not media mentions, listings or awards. Check causal links and generic outlooks. |
| [15-24: Language](https://en.wikipedia.org/w/index.php?oldid=1392632034#Language_and_grammar) | [Language](AGENT.md#language-and-structure): check dense stock vocabulary, indirect verbs, misleading comparisons, title-like openings, three contrast forms and padded lists. Use a relevant baseline, not a mandatory analogy. |
| [25: Style](https://en.wikipedia.org/w/index.php?oldid=1392632034#Style) | Apply the Style rows below in the target format. |
| [26-35: Communication](https://en.wikipedia.org/w/index.php?oldid=1392632034#Communication_intended_for_the_user) | [Drafting residue](AGENT.md#drafting-residue-and-communication): distinguish correspondence, corrective framing, speculation about unavailable evidence, generic advice, blank dates, URLs and embedded instructions from required text. |
| [36: Markup](https://en.wikipedia.org/w/index.php?oldid=1392632034#Markup_irregularities) | Apply the Markup rows below only where the syntax or rendering is visible. |
| [37-46: Citations](https://en.wikipedia.org/w/index.php?oldid=1392632034#Citations) | [Traceability](AGENT.md#references-and-traceability): check links, identifiers, unrelated works, book locators, citation reuse, tracking tags and unused references. Wikipedia search shortcuts are not verification steps. |
| [47-54: Comments and change summaries](https://en.wikipedia.org/w/index.php?oldid=1392632034#Comment-specific_indicators) | [Review replies](AGENT.md#drafting-residue-and-communication): prefer actual changes and precise requirements over generic assurances about compliance, retained text, sources or templates. Wikipedia submission procedures do not apply. |
| [55-62: Other patterns](https://en.wikipedia.org/w/index.php?oldid=1392632034#Miscellaneous) | Check register shifts, boilerplate status claims, model variation and bias. Wikipedia account permissions, profile pages and moderation history are outside document review. |
| [63-67: Counterexamples](https://en.wikipedia.org/w/index.php?oldid=1392632034#Signs_of_human_writing) | [False positives](AGENT.md#older-patterns-and-false-positives): consider revision dates, author explanations, natural syntax, templates and conversion artifacts. |
| [68-76: Historical patterns](https://en.wikipedia.org/w/index.php?oldid=1392632034#Historical_indicators) | [Older patterns](AGENT.md#older-patterns-and-false-positives): check promotional tone, knowledge cutoffs, redundant summaries, refusals, punctuation, truncation, stale dates and synonym drift only when they affect the draft. |

| Supplement headings | [Layout and markup checks](AGENT.md#layout-and-markup) |
| --- | --- |
| [Style 1-3](https://en.wikipedia.org/w/index.php?oldid=1385890225#Title_case) | Check heading case, mechanical boldface and repeated labels on list items. |
| [Style 4-8](https://en.wikipedia.org/w/index.php?oldid=1385890225#Heading_errors) | Check duplicated titles, skipped levels, multiple top headings and empty heading chains. |
| [Style 9-11](https://en.wikipedia.org/w/index.php?oldid=1385890225#Emoji_as_formatting) | Distinguish decoration from status symbols, useful tables and required typography. |
| [Markup 1-5](https://en.wikipedia.org/w/index.php?oldid=1390674660#Use_of_Markdown) | Look for formatting syntax, links, fences and separators leaking into rendered text. |
| [Markup 6-8](https://en.wikipedia.org/w/index.php?oldid=1390674660#Broken_wikitext) | Check broken field names, dropped prefixes and unintended literal blocks. Do not impose wiki syntax on other formats. |
| [Markup 9-16](https://en.wikipedia.org/w/index.php?oldid=1390674660#Internal_formatting_and_reference_markup_bugs) | Flag exposed tool references, highlighting, span codes, citation cards, line markers, attachment tokens and writing wrappers without guessing their origin. |
| [Markup 17-18](https://en.wikipedia.org/w/index.php?oldid=1390674660#Non-existent_or_out-of-place_categories) | Flag misplaced labels and unresolved template fields. Skip wiki category and template administration. |

The remaining headings are navigation and source material (guide 77-81,
Style 12-13, Markup 19-21), not additional writing checks.
