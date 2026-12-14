"""Dependency-light integrity and dashboard tests for the final package."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path

import lightgbm as lgb
import pyarrow.parquet as pq
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "01_Application/app.py"
PAGES = (
    "Overview",
    "Risk Queue",
    "Customer Explorer",
    "Model Performance",
    "Batch Scoring",
    "Methodology",
)

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

class PackageIntegrityTests(unittest.TestCase):
    def test_manifest_hashes_match(self) -> None:
        manifest_path = ROOT / "MANIFEST.json"
        if not manifest_path.is_file():
            self.skipTest("MANIFEST.json is generated when the package is finalized")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(manifest["file_count"], 20)
        for item in manifest["files"]:
            path = ROOT / item["path"]
            self.assertTrue(path.is_file(), item["path"])
            self.assertEqual(path.stat().st_size, item["size_bytes"], item["path"])
            self.assertEqual(sha256(path), item["sha256"], item["path"])

    def test_model_schema_and_operating_policy_agree(self) -> None:
        schema = json.loads(
            (ROOT / "02_Model/feature_schema.json").read_text(encoding="utf-8")
        )
        summary = json.loads(
            (ROOT / "03_Results/final_model_summary.json").read_text(
                encoding="utf-8"
            )
        )
        booster = lgb.Booster(model_file=str(ROOT / "02_Model/lgbm_anomaly.txt"))
        policy = summary["operating_policy"]

        self.assertEqual(booster.num_feature(), 64)
        self.assertEqual(booster.num_feature(), len(schema["features"]))
        self.assertEqual(len(schema["features"]), len(set(schema["features"])))
        self.assertEqual(schema["decision_threshold"], policy["threshold"])
        self.assertEqual(schema["operating_policy"], "assistive_precision_first_review")
        self.assertGreater(policy["final_evaluation_metrics"]["precision"], 0.75)
        self.assertLess(policy["final_evaluation_metrics"]["alert_rate"], 0.30)

    def test_pseudonymized_dashboard_sample_is_bounded(self) -> None:
        table = pq.read_table(
            ROOT / "02_Data/validation_sample.parquet",
            columns=["pseudonym", "probability", "predicted_anomaly"],
        )
        frame = table.to_pandas()
        self.assertEqual(len(frame), 40_000)
        self.assertEqual(frame["pseudonym"].nunique(), 5_000)
        self.assertTrue(frame["probability"].between(0, 1).all())
        self.assertTrue(frame["predicted_anomaly"].isin([0, 1]).all())

class DashboardSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.environment = tempfile.TemporaryDirectory()
        os.environ["CASHFLOWAI_ANOMALY_ROOT"] = str(ROOT)

    @classmethod
    def tearDownClass(cls) -> None:
        os.environ.pop("CASHFLOWAI_ANOMALY_ROOT", None)
        cls.environment.cleanup()

    def test_every_dashboard_page_renders_without_exception(self) -> None:
        for page in PAGES:
            with self.subTest(page=page):
                app = AppTest.from_file(str(APP), default_timeout=90)
                app.run()
                if page != "Overview":
                    app.sidebar.radio[0].set_value(page)
                    app.run()
                self.assertEqual(
                    len(app.exception),
                    0,
                    [error.value for error in app.exception],
                )

if __name__ == "__main__":
    unittest.main(verbosity=2)
