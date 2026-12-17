# Is the metered flow consistent with the labyrinth model?

This synthetic standstill test covers one compressor end. A local line
feeds a cavity where methane divides between the process labyrinth and a
dry seal face. Other ends, buffer gas and separation gas have independent
supplies. Assume steady inventory and synchronized, calibrated mass meters.

## Reproduce the model

Use [standstill.xml](standstill.xml) with a gauge reference of 1.01325 bara.
Confirm 5.0 bara upstream, 4.0 bara downstream and 320 K. Use pure methane in
`SystemSrkEos` with the classic mixing rule. The stator has five teeth,
3 mm pitch, 2.5 mm height and 0.25 mm tips. The shaft diameter is 100 mm
and radial clearance is 0.20 mm. Speed and swirl are zero.

Use the skill to check inputs and run each method separately. The following
values come from `LabyrinthSealFlowCalculator` on NeqSim 3.31.0 at
[revision a64e3225](https://github.com/equinor/neqsim/commit/a64e3225872b266263a33153714f020e13d8da81).
NEUMANN uses the original modified pressure-squared equation. Rates are
rounded to six decimal places. All five methods were unchoked at 4 bara
with no reported inlet liquid or validity violations.

| Method | Flow at 4 bara (kg/s) | Choked at 1.2 bara | Choked at 1.0 bara |
| --- | ---: | --- | --- |
| STODOLA | 0.014774 | No | No |
| EGLI | 0.025786 | No | No |
| VERMES | 0.027625 | No | Yes |
| KEARTON | 0.021165 | Yes | Yes |
| NEUMANN | 0.018117 | No | Yes |

Only the receiver pressure changes across the table. NEUMANN at 1.0 bara
gives 0.030996 kg/s with a final tooth pressure of 1.139 bara. The choked
profile ends above the receiver. At the original receiver pressure of
4.0 bara, changing the radial clearance to 0.18 and 0.22 mm gives
0.016038 and 0.020220 kg/s respectively with NEUMANN.

## Reconcile the nominal case

The synthetic supply meter reads 0.0200 ± 0.0003 kg/s. A separate meter
measures face leakage of 0.0015 ± 0.0002 kg/s. The remainder attributable
to the labyrinth is 0.0185 kg/s. Treating both uncertainties as absolute
bounds gives a conservative interval of 0.0180 to 0.0190 kg/s.

The observed flow exceeds the nominal NEUMANN estimate by 0.000383 kg/s,
within the combined meter bounds. At nominal clearance, the other four
estimates fall outside that interval. The NEUMANN clearance range is wider
than the meter interval. Verify actual clearance and repeat at independent
pressure points before judging the correlation. A single match cannot
establish seal condition or validate the running machine.

If the face meter is unavailable, report the supply measurement and the
model separately. The labyrinth residual becomes unresolved. Qualified
human review is required.
