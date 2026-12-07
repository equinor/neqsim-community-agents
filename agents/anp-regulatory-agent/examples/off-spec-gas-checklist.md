# Off-spec gas checklist (ANP)

1. Region and delivery point confirmed (North, Northeast, Centro-Oeste/Southeast/South).
2. Values on the ANP basis: 293.15 K, 101.325 kPa, dry. Gas at 15 C converted with `convert_volumetric_basis`.
3. Gross calorific value, relative density and Wobbe from NeqSim ISO 6976 (not hand calculated).
4. Water dew point referred to 1 atm; hydrocarbon dew point read at 4.5 MPa on the dew curve.
5. H2S, total sulfur, oxygen, mercury from analyser or laboratory data with method and date.
6. `AnpGasSpecification.screen` run; margins closest to zero listed.
7. Each failing parameter: limit, region column, instrument (RANP 16/2008 chain or 982/2025) quoted.
8. Levers tested in the NeqSim process model and every parameter re-screened.
9. `annex_verified` and all `recalled_verify` instruments disclosed in the report.
10. Rules confirmed against the current published ANP resolution; human review recorded.
