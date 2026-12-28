"""Check the change workflow at the community agent and skill boundary."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
AGENT = ROOT / "agents" / "process-plant-3d-design-agent"


def test_plant_edit_handoffs():
    manifest = yaml.safe_load((AGENT / "agent.yaml").read_text())
    assert {"neqsim-process-plant-3d-design", "neqsim-plant-layout-study"} <= set(
        manifest["required_skills"]
    )
    assert (
        "baseline_layout_revision_and_requested_displacement_for_edits"
        in manifest["inputs"]
    )
    assert "affected_connections_and_stale_results_for_edits" in manifest["outputs"]
    assert manifest["human_review_required"]
    workflow = (
        (AGENT / "AGENT.md")
        .read_text()
        .split("## Moving equipment")[1]
        .split("\n# ")[0]
    )
    for agent in (
        "piping-mechanical-agent",
        "process-engineer-agent",
        "engineering-3d-illustration-agent",
    ):
        assert agent in manifest["coordinated_agents"]
        assert agent in workflow
    for term in (
        "compare_layout_routes",
        "connection_id",
        "delta_length_m",
        "SCREENING_ESTIMATE",
        "stale",
    ):
        assert term in workflow
