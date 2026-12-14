"""Tests for the balanced final-delivery backlog and portfolio governance."""

from __future__ import annotations

import importlib.util
import json
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs/project_management/github_backlog.json"
SCRIPT = ROOT / "scripts/setup_github_backlog.py"


def load_script_module():
    spec = importlib.util.spec_from_file_location("setup_github_backlog", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load backlog script")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BacklogManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_equal_balanced_allocation(self) -> None:
        tasks = self.manifest["tasks"]
        owner_counts = Counter(task["owner"] for task in tasks)
        owner_points = Counter()
        for task in tasks:
            owner_points[task["owner"]] += int(task["points"])
        self.assertEqual(len(tasks), 15)
        self.assertEqual(owner_counts, {"mert": 5, "rahul": 5, "mekha": 5})
        self.assertEqual(owner_points, {"mert": 20, "rahul": 20, "mekha": 20})
        self.assertEqual(len({task["id"] for task in tasks}), 15)

    def test_labels_milestones_and_constraints_are_defined(self) -> None:
        label_names = {label["name"] for label in self.manifest["labels"]}
        milestone_names = {item["title"] for item in self.manifest["milestones"]}
        assessment_labels = {
            "assessment:portfolio",
            "assessment:reflection",
            "assessment:presentation",
        }
        for task in self.manifest["tasks"]:
            self.assertIn(f"owner:{task['owner']}", task["labels"])
            self.assertTrue(assessment_labels.intersection(task["labels"]))
            self.assertIn("status:ready", task["labels"])
            self.assertIn(task["milestone"], milestone_names)
            self.assertTrue(set(task["labels"]).issubset(label_names))
            self.assertTrue(task["acceptance"])

    def test_issue_body_contains_marker_and_acceptance(self) -> None:
        module = load_script_module()
        task = self.manifest["tasks"][0]
        body = module.build_issue_body(task)
        self.assertIn("<!-- cashflowai-backlog-id: PM-01 -->", body)
        self.assertIn(task["objective"], body)
        self.assertIn("Acceptance criteria", body)
        self.assertIn(task["acceptance"][0], body)

    def test_readme_and_contribution_evidence_are_honest(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        contributions = (
            ROOT / "docs/project_management/team_contributions.md"
        ).read_text(encoding="utf-8")
        self.assertIn("TEAM_NUMBER_TO_CONFIRM", readme)
        self.assertIn("Annotated portfolio table of contents", readme)
        for name in ("Mert Pehlivan", "Rahul Ravi", "Mekha Molly Raju"):
            self.assertIn(name, readme)
        self.assertIn("20 planned points", readme)
        self.assertIn("TO CONFIRM", contributions)
        self.assertIn("claim about historical contribution", readme)
        self.assertIn("student-authored", contributions)
        self.assertIn(
            "CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection",
            readme,
        )
        self.assertNotIn(
            "CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Forecasting",
            readme,
        )
        self.assertIn(
            "CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection",
            self.manifest["repository"],
        )

    def test_final_presentation_is_present_and_linked(self) -> None:
        presentation = (
            ROOT / "docs/presentation/CashFlowAI_Final_Presentation.pptx"
        )
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertTrue(presentation.is_file())
        self.assertGreater(presentation.stat().st_size, 500_000)
        self.assertIn(
            "docs/presentation/CashFlowAI_Final_Presentation.pptx",
            readme,
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
