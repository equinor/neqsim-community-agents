# Synthetic route study specification

Use the public frozen 60 km route in the native `PipelineHydrotestPlanTest.workedRoute` case.
The 100 m grid gives 600 spans; preserve their incoming and outgoing material constraints.
Compare Class 1 walls of 9.53, 10.31, 11.13 and 11.91 mm, holding Class 2 at 11.91 mm and
Class 3 at 14.27 mm. Expected native minimum-section counts are respectively 17, 7, 5 and 3.
These are test expectations for this scenario, not previously executed output from this agent.

The coordinator should produce the following evidence:

1. A runtime/API record or an explicit `BLOCKED_RUNTIME_CAPABILITY` for each missing native method.
2. Raw/processed survey provenance and a fixed baseline route and class/facility basis.
3. B31 source-factor records with `CODE_TABLE_VERIFICATION_OPEN` for illustrative table values.
4. Per-wall native steel, test-section, pressure-window and fill-volume results, retaining both
   constraints at every joint and the independent native partition regression result.
5. Signed hot/cold/test/shutdown restraint cases and the supplied soil sensitivity bounds.
6. Fluid and decompression evidence with unsupported fracture domains preserved as referrals.
7. The native route fixture outcomes, including a failed empty buoyancy check and passing filled
   case, a failing railway stress example, and explicit insufficient-cover/density-limit cases.
8. A report linking each number to its native request/result and naming required human review.

Use the core implementation's checked-in fixtures and tests at the reviewed commit. Do not
regenerate the example buildings or translate the Java equations into agent instructions.
The final artifact must state which cases were actually run and which remain blocked or unassessed.
