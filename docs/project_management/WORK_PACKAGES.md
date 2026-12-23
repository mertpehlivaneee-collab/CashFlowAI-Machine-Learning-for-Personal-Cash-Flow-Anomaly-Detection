# Work Packages

Source: `CashFlowAI_Updated_Project_Proposal.docx`, section 6.

| Work package | Proposal schedule | Lead / support | Required output | Linked GitHub issues | Evidence status |
| --- | --- | --- | --- | --- | --- |
| WP1 - Research, dataset access, risk assessment and research design | Weeks 1-2 | All team members | Project plan and documented data decision | No standalone open issue; covered by proposal and risk/decision records | Proposal and risk/decision documentation present; real historical review dates not supplied |
| WP2 - Data preparation, aggregation and feature engineering | Weeks 2-4 | Mert Pehlivan | Reproducible audited data pipeline and model-ready dataset | #4, #7, #13 | Technical sample, schema, validation and reproduction files present |
| WP3 - Classification modelling and model comparison | Weeks 4-6 | Rahul Ravi | Versioned experiments and model comparison | #8 | Benchmark code and model-selection metrics present |
| WP4 - Chronological evaluation, leakage checks, calibration and selection | Weeks 6-8 | Mert Pehlivan and Rahul Ravi | Comparison report, calibration and model selection | #2, #5, #14 | Final summary, calibration and reproduction evidence present |
| WP5 - Dashboard, testing, documentation, portfolio and presentation | Weeks 7-9 | Mekha Molly Raju | Dashboard, tests, README, portfolio evidence and presentation rehearsal | #1, #3, #6, #9, #15 | Application, tests and README present; external report and rehearsal evidence require human confirmation |

## GitHub representation

Each issue has:

- a `wp:WP*` or `wp:cross-cutting` label;
- a `Work package` project field;
- a `Planned week or iteration` project field;
- a `Planned owner` and `Workload points` project field.

The existing assessment milestones remain attached to the issues. Five
additional WP milestones represent the proposal's week-based schedule without
inventing exact calendar due dates.

## Dependency order

```text
WP1 -> WP2 -> WP3 -> WP4
                 \-> WP5 (dashboard and integration can begin once model outputs stabilise)
```

WP1 and WP2 provide the data contract. WP3 produces model candidates, WP4
selects and evaluates the final candidate, and WP5 integrates verified outputs
into the dashboard and project documentation.

## Verified technical mapping

- WP2 data contract: `02_Model/feature_schema.json`, `02_Data/`
- WP3 comparison: `07_Reproduction/benchmark_candidates.py`,
  `03_Results/model_selection_metrics.csv`
- WP4 evaluation: `07_Reproduction/train_final_anomaly_model.py`,
  `03_Results/final_model_summary.json`, `03_Results/threshold_calibration.csv`
- WP5 application and tests: `01_Application/`, `tests/test_package.py`

No work-package responsibility or schedule was changed.
