# Example: a gas compression plant

Synthetic case: three-phase inlet separator, cooler, scrubber, compressor and
aftercooler; lean gas, 3 MSm³/d at 50 bara and 60 °C, export at 100 bara.

Expected behaviour: the agent solves the cases, proposes modules (separation,
compression, utilities and flare, electrical), lists the checklist items with their
status, runs the core layout study before drawing each module, and reports the
guessed values and the review findings. For synthetic geometry use the onshore
gas-plant demonstration in `neqsim layout-study` and the skill's layout-review
example. Declare jurisdiction, wind, occupied buildings and actual source access
or record them as unknown; keep the source-rule statuses separate from geometry.
Draw the selected alternative, rerun the checks after changing the layout and
show the updated table even without an explicit standards request. A synthetic
assumption is not a qualified standards clearance.
