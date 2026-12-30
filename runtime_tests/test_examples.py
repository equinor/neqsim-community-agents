import math
import runpy
from pathlib import Path

import pytest

EXAMPLES = (
    Path(__file__).resolve().parents[1]
    / "agents"
    / "reservoir-to-facility-screening-agent"
    / "examples"
)


def test_reservoir_to_host_example_executes(capsys):
    runpy.run_path(str(EXAMPLES / "reservoir_to_host_example.py"), run_name="__main__")

    output = capsys.readouterr().out
    assert "RESERVOIR-TO-HOST SCREENING" in output
    assert "Screening arrival pressure falls below" in output


def test_planning_example_executes_without_plotting():
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))

    result = example["run_chain"](example["BASE_OFFTAKE_SM3_PER_DAY"])

    assert len(result["years"]) == len(result["reservoir_p"])
    assert len(result["years"]) > 1
    assert result["reservoir_p"][-1] < result["reservoir_p"][0]
    assert result["cumulative"][-1] > result["cumulative"][0]
    assert result["first_shortfall_year"] is not None


def test_rate_sweep_uses_one_gradient_basis():
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))
    for rate, first_failure in [(4e6, 8), (6e6, 5), (8e6, 3), (10e6, 2), (12e6, 2)]:
        result = example["run_chain"](rate)
        assert result["first_shortfall_year"] == first_failure
        assert result["feasible_years"] == first_failure - 1
        # Independent first-year balance on the synthetic reference point.
        pressure = 300 - 220 * rate * 365 / 20e9
        expected = pressure - rate / 190000 - 40 - 12 * (rate / 8e6) ** 2 - 20
        # Routing reports pressure to 0.001 bar and rate to 0.001 Sm3/day.
        assert abs(result["arrival_p"][0] - expected) <= 0.001
        assert result["field_rate"][0] == rate
        assert result["cumulative"][0] == rate * 365


def test_depletion_and_invalid_arrival_are_distinct():
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))
    result = example["run_chain"](8e6)
    assert result["arrival_p"][2] == 89.535
    assert math.isnan(result["arrival_p"][5])
    assert result["field_rate"][5] == 8e6
    assert result["cumulative"][6] == 20e9
    assert all(rate == 0 for rate in result["field_rate"][6:])
    assert all(math.isnan(value) for value in result["arrival_p"][6:])


def test_absent_arrival_cannot_count_as_feasible(monkeypatch):
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))
    from reservoir_to_host_example import MANIFOLD as manifold

    monkeypatch.setitem(manifold, "riser_dp_bar", 250.0)
    result = example["run_chain"](8e6)
    assert result["first_shortfall_year"] == 1
    assert result["feasible_years"] == 0


def test_missing_reference_fails_before_reporting_a_window(monkeypatch):
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))
    from reservoir_to_host_example import MANIFOLD as manifold

    monkeypatch.delitem(manifold, "reference_rate_sm3_per_day")
    with pytest.raises(ValueError, match="reference_rate_sm3_per_day"):
        example["run_chain"](8e6)


def test_old_routing_contract_cannot_silently_ignore_reference(monkeypatch):
    example = runpy.run_path(str(EXAMPLES / "reservoir_to_host_planning.py"))
    from types import SimpleNamespace

    def old_evaluate(self, **kwargs):
        return SimpleNamespace(manifolds=[SimpleNamespace(total_rate_sm3_per_day=8e6)])

    monkeypatch.setattr(example["ProductionNetworkModel"], "evaluate", old_evaluate)
    with pytest.raises(ValueError, match="production-network-routing 2.0"):
        example["run_chain"](8e6)
