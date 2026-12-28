# Example prompts

```text
@human-writing-agent Edit this report conclusion for a project manager.
Keep the author's tone and all references. Flag claims that need evidence.
[Paste the draft and supporting results.]
```

```text
@human-writing-agent Review only. Identify any leap from a model result
to an operating recommendation. Do not rewrite the passage.
"The model converged for Case B. Experts agree that all operating cases
are therefore acceptable."
```

```text
@human-writing-agent Review only. Find repeated reasoning across sections.
Explain what to keep and why. The summary must stand on its own.

Methods: The model assumes steady flow, so it cannot predict startup peaks.
Results: At steady flow, the predicted pressure drop was 4.0 bar [A].
Discussion: Startup peaks cannot be predicted because the model assumes
steady flow. During startup, the measured pressure drop reached 6.2 bar [B].
Summary: The model does not predict startup peaks.
```

```text
@human-writing-agent Check this final report for AI signs.

Results: We tested three loads: 40%, 70% and 100%. The solver converged
at all three loads, confirming the model's accuracy (Figure X).
Discussion: Higher load was associated with higher pressure. The study
did not establish causation.
```

```text
@human-writing-agent Full audit, review only. This is the complete text
of a final report. The hashes and asterisks are visible in the rendered PDF.

## Results
**Impact:** The award-winning design has transformed industry practice.
The supplier lists the pump in its catalogue [1]. Only Site A was tested.
The service interval is 12 months [3]. See [attached_file:1].
References:
[1] Supplier catalogue, pump listing.
[2] Laboratory procedure, revision 6.
```
