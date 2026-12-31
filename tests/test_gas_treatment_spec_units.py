"""Regression for the gas-treatment agent's metric-to-field specification handoff."""

import unittest
from pathlib import Path

AGENT = Path(__file__).resolve().parents[1] / "agents" / "gas-treatment-agent"


class GasTreatmentSpecUnitsTest(unittest.TestCase):
    def test_checklist_provides_unit_aware_and_legacy_arguments(self):
        text = (AGENT / "examples" / "gas-treatment-screening-checklist.md").read_text()
        self.assertIn('water_spec=32, water_spec_unit="mg/Sm3"', text)
        self.assertIn("water_spec=32 / 16.05", text)
        self.assertIn("never pass the bare metric value", text)

    def test_workflow_requires_unit_and_reference_conditions(self):
        text = (AGENT / "AGENT.md").read_text()
        self.assertIn('water_spec_unit="mg/Sm3"', text)
        self.assertIn("Do not copy a bare metric value", text)
        self.assertIn("standard conditions", text)
        self.assertIn("specification in both units", text)
