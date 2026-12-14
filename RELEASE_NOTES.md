# CashFlowAI v2.1 - Lean Personal Cash-Flow Anomaly Detection

Lean runnable release of the CashFlowAI personal cash-flow anomaly detection
project. Presentation, report, screenshot, figure and portfolio-only files are
excluded from this repository and release package.

## Included

- Tuned LightGBM anomaly classifier
- 64-feature past-only schema
- Bounded pseudonymized dashboard sample
- Later-validation metrics and threshold calibration
- Precision-first human-review policy
- Six-page Streamlit dashboard
- Package integrity and UI tests
- Benchmark and final-model reproduction code
- Package verification script
- Pinned runtime dependencies

## Evaluation

- Later-validation rows: 800,000
- ROC-AUC: 0.8342
- PR-AUC: 0.7545
- Default review threshold: 0.5744
- Review precision: 0.7944
- Review recall: 0.4812
- Review-queue rate: 20.57%

## Excluded

- Raw LabX data and archives
- Original customer identifiers
- Reports, slides, screenshots and figures
- Project-management and assessment-only documentation
- Chronological test outcomes

## Status

Runnable prototype and tests are complete. The chronological test period
remains locked. Unattended production use is not approved.
