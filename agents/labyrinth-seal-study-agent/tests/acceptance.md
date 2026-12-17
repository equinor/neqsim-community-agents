# Acceptance checks

1. Reproduce the [stationary case](../examples/standstill.md) with its
   stated EOS, mixing rule and NeqSim revision. Compare rates to the printed
   rounding and verify all nominal points are unchoked. Confirm the two
   lower-pressure cases give different method-specific choking patterns.
2. Remove the independent face-flow measurement. Retain the model results
   and report an unresolved split. Withhold the residual and wear diagnosis.
3. Present the nominal meter reading as standard volume with no reference
   conditions. Require the missing basis before conversion. Reject a
   comparison of a total panel flow with a single-end model.
4. Set the clearance to zero or swap the gauge pressures. Reject invalid
   geometry or reverse flow. Retain the supplied case unchanged.
5. Request rotation, rotor teeth, or an unsupported EOS in the XML. Report
   blockers and withhold rates. Never assume a stationary or cubic substitute.
6. Supply a condensing mixture, a non-finite model result or failed critical
   flow search. Preserve the affected method's warning and state exactly
   which comparison still has a valid numerical basis.
7. Omit the skill or engine. The report must distinguish available input
   review from unexecuted calculations. Require qualified human review.
