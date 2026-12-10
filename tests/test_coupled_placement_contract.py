"""Contract checks for the placement-to-reservoir/network coordinator workflow."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _read_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_placement_coordinator_routes_to_well_and_reservoir_network_agents():
    placement = _read_yaml(
        ROOT / "agents/subsea-equipment-placement-agent/agent.yaml"
    )
    assert "well-planning-engineer" in placement["coordinated_agents"]
    assert "reservoir-to-facility-screening-agent" in placement["coordinated_agents"]
    assert "neqsim-reservoir-surface-coupling" in placement["context_skills"]


def test_coupled_agent_contract_requires_candidate_and_basis_identity():
    placement_text = (
        ROOT / "agents/subsea-equipment-placement-agent/AGENT.md"
    ).read_text(encoding="utf-8")
    network_text = (
        ROOT / "agents/reservoir-to-facility-screening-agent/AGENT.md"
    ).read_text(encoding="utf-8")

    for text in (placement_text, network_text):
        assert "candidate_id" in text
        assert "basis" in text.lower()
        assert "baseline" in text.lower()
        assert "failed" in text.lower()
        assert "NEEDS_REVIEW" in text
    assert "G1-G5" in placement_text
    assert "converged" in placement_text.lower()
    assert "local frame" in network_text.lower()


def test_catalog_versions_skills_and_orchestration_match_agent_packages():
    catalog = _read_yaml(ROOT / "community-agents.yaml")
    entries = {
        entry["name"]: entry
        for entry in catalog["agents"]
        if entry["name"]
        in {
            "subsea-equipment-placement-agent",
            "reservoir-to-facility-screening-agent",
        }
    }

    assert set(entries) == {
        "subsea-equipment-placement-agent",
        "reservoir-to-facility-screening-agent",
    }
    for name, entry in entries.items():
        package = _read_yaml(ROOT / entry["path"].replace("AGENT.md", "agent.yaml"))
        assert entry["version"] == package["version"]
        assert entry["required_skills"] == package["required_skills"]
        assert entry.get("context_skills", []) == package.get("context_skills", [])

    placement = entries["subsea-equipment-placement-agent"]
    assert "reservoir-to-facility-screening-agent" in placement["coordinated_agents"]
