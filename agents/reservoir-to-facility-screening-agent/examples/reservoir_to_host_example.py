"""End-to-end reservoir-to-host screening for an example gas field.

This script couples two public community skills to show how a reservoir fluid is
screened from the reservoir, through wells and a manifold, along a flowline and
riser, to the arrival pressure at a host platform - and how that develops with
time as the reservoir depletes.

Chain:
  1. reservoir-depletion-screening  -> reservoir pressure vs time
  2. production-network-routing      -> wells -> manifold -> flowline/riser -> host

It is a transparent screening placeholder only. Real work must use validated
NeqSim tools: SimpleReservoir (runTransient), PipeBeggsAndBrills, and the NeqSim
MCP runReservoir / runPipeline / runProcess / runFlowAssurance workflows.

Run from this folder:
    python reservoir_to_host_example.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

# --- Make the two community skill packages importable (src/ layout) ----------
sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[4]
        / "neqsim-community-skills/skills/field-development/neqsim-reservoir-depletion-screening/src"
    ),
)
sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[4]
        / "neqsim-community-skills/skills/subsea/neqsim-production-network-routing/src"
    ),
)

from production_network_routing import ManifoldResult, ProductionNetworkModel
from reservoir_depletion_screening import DepletionStep, ReservoirDepletionModel

# --- Example case ------------------------------------------------------------
# A small subsea gas field: two wells route through one manifold, then an 8 km
# flowline and a 20 bar riser bring the fluid to a host that needs 90 bara.

FLUID_TYPE = "gas"
INITIAL_PRESSURE_BARA = 300.0
ABANDONMENT_PRESSURE_BARA = 80.0
RECOVERABLE_VOLUME_SM3 = 20.0e9  # 20 Gsm3 recoverable gas
OFFTAKE_RATE_SM3_PER_DAY = 8.0e6  # 8 MSm3/day plateau target
YEARS = 15.0

REQUIRED_ARRIVAL_BARA = 90.0

# Fixed tubing and riser losses are synthetic screening assumptions.
TUBING_LOSS_BAR = 40.0  # flowing bottomhole -> tubing head (well + completion)

WELLS = (
    {"name": "WELL-A", "manifold": "MAN-1", "pi": 1.0e5},
    {"name": "WELL-B", "manifold": "MAN-1", "pi": 0.9e5},
)
MANIFOLD = {
    "name": "MAN-1",
    "flowline_length_km": 8.0,
    # Synthetic reference point. Keep it fixed across all plateau scenarios.
    "pressure_gradient_bar_per_km": 1.5,
    "reference_rate_sm3_per_day": 8.0e6,
    "riser_dp_bar": 20.0,
}


def route_step(
    step: DepletionStep, network: ProductionNetworkModel
) -> ManifoldResult | None:
    """Route the end-of-year dry gas target, or return no flowing state.

    Both wells see the same reservoir pressure and drawdown. Inverting the
    routing skill's linear inflow law gives drawdown = target / sum(PI).
    The target is a scenario input, not a prediction of deliverability.
    """
    if step.depleted or step.hydrocarbon_rate_sm3_per_day == 0:
        return None
    target = step.hydrocarbon_rate_sm3_per_day
    drawdown = target / sum(w["pi"] for w in WELLS)
    bottomhole = step.pressure_bara - drawdown
    thp = bottomhole - TUBING_LOSS_BAR
    if thp <= 0:
        return None
    wells = [
        {
            "name": well["name"],
            "manifold": well["manifold"],
            "reservoir_pressure_bara": step.pressure_bara,
            "flowing_bottomhole_pressure_bara": bottomhole,
            "productivity_index_sm3_per_day_bar": well["pi"],
            "tubing_head_pressure_bara": thp,
        }
        for well in WELLS
    ]
    result = network.evaluate(
        wells=wells,
        manifolds=[MANIFOLD],
        host_name="HOST",
        required_arrival_pressure_bara=REQUIRED_ARRIVAL_BARA,
    )
    manifold = result.manifolds[0]
    if (
        getattr(manifold, "reference_rate_sm3_per_day", None)
        != MANIFOLD["reference_rate_sm3_per_day"]
    ):
        raise ValueError(
            "Use production-network-routing 2.0 or later with the specified reference rate"
        )
    # Each of two well rates is rounded to 0.001 Sm3/day by the skill.
    if not math.isclose(
        manifold.total_rate_sm3_per_day, target, rel_tol=0, abs_tol=0.001
    ):
        raise ValueError("Routed rate differs from the reservoir target")
    return manifold


def main() -> None:
    # --- Step 1: reservoir pressure vs time ---------------------------------
    reservoir_model = ReservoirDepletionModel()
    depletion = reservoir_model.evaluate(
        fluid_type=FLUID_TYPE,
        initial_pressure_bara=INITIAL_PRESSURE_BARA,
        abandonment_pressure_bara=ABANDONMENT_PRESSURE_BARA,
        recoverable_volume_sm3=RECOVERABLE_VOLUME_SM3,
        offtake_rate_sm3_per_day=OFFTAKE_RATE_SM3_PER_DAY,
        years=YEARS,
    )

    print("=" * 72)
    print("RESERVOIR-TO-HOST SCREENING (example gas field)")
    print("=" * 72)
    print(f"Fluid                : {depletion.fluid_type}")
    print(f"Initial pressure     : {depletion.initial_pressure_bara:.1f} bara")
    print(f"Abandonment pressure : {depletion.abandonment_pressure_bara:.1f} bara")
    print(f"Recoverable volume   : {RECOVERABLE_VOLUME_SM3 / 1e9:.1f} Gsm3")
    print(
        f"Flowline basis       : {MANIFOLD['pressure_gradient_bar_per_km']} bar/km at {MANIFOLD['reference_rate_sm3_per_day']:g} Sm3/day"
    )
    print(
        "Routed targets are before the host pressure check. Pressures in bara, rates in Sm3/day."
    )
    print(f"Required arrival     : {REQUIRED_ARRIVAL_BARA:.1f} bara at host")
    print(f"Reservoir verdict    : {depletion.depletion_warning}")
    print()

    # --- Step 2: route wells -> manifold -> host for each year ---------------
    network_model = ProductionNetworkModel()

    header = (
        f"{'Year':>4} {'Pres':>7} {'WellTHP':>8} {'Routed':>11} "
        f"{'Arrival':>8} {'Margin':>8}  Verdict"
    )
    print(header)
    print("-" * len(header))

    first_shortfall_year = None
    for step in depletion.steps:
        res_p = step.pressure_bara
        man = route_step(step, network_model)
        if man is None:
            reason = "depleted" if step.depleted else "no lift"
            print(
                f"{step.year:>4.0f} {res_p:7.1f} {reason:>8} {0:11.0f} {'n/a':>8} {'n/a':>8}  shut-in"
            )
            if not step.depleted and first_shortfall_year is None:
                first_shortfall_year = step.year
            continue

        well_thp = man.manifold_pressure_bara
        arrival = man.arrival_pressure_bara
        margin = man.arrival_margin_bar
        arrival_str = "n/a" if arrival is None else f"{arrival:8.1f}"
        margin_str = "n/a" if margin is None else f"{margin:8.1f}"

        if first_shortfall_year is None and man.arrival_warning == "high":
            first_shortfall_year = step.year

        print(
            f"{step.year:>4.0f} {res_p:7.1f} {well_thp:8.1f} "
            f"{man.total_rate_sm3_per_day:11.0f} "
            f"{arrival_str} {margin_str}  {man.arrival_warning}"
        )

    print()
    if first_shortfall_year is None:
        print("Host requirement met at all flowing year ends.")
    else:
        print(
            "Screening arrival pressure falls below the host requirement or becomes unavailable "
            f"around year {first_shortfall_year:.0f}."
        )

    print()
    print("NOTE: screening placeholder only. For design-grade results use NeqSim")
    print("SimpleReservoir (runTransient), PipeBeggsAndBrills, and MCP")
    print("runReservoir / runPipeline / runProcess / runFlowAssurance. Qualified")
    print("human review is required before any decision.")


if __name__ == "__main__":
    main()
