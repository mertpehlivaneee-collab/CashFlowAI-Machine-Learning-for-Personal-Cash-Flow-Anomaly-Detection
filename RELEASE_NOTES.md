# CashFlowAI v2.0 - Personal Cash-Flow Anomaly Detection

This is the final anomaly-detection release for the CashFlowAI primary
repository. It supersedes the historical `v1.0-primary-final` forecasting
release while preserving that earlier release and the repository history.

## Included

- Trained tuned LightGBM anomaly classifier
- 64-feature past-only schema
- Dashboard-ready pseudonymized sample
- Final later-validation metrics and threshold calibration
- Precision-first human-review policy
- Six-page Streamlit dashboard
- Automated package and project-governance tests
- Reproduction code and package verification
- Illustrated comprehensive report
- Analysis figures and dashboard screenshots
- Final 17-slide presentation with speaker notes
- Balanced GitHub Issues, labels and milestones for assessment delivery

## Headline evaluation

- Later-validation rows: 800,000
- ROC-AUC: 0.8342
- PR-AUC: 0.7545
- Default review threshold: 0.5744
- Review precision: 0.7944
- Review recall: 0.4812
- Review-queue rate: 20.57%

The anomaly is two-sided and compares a customer with their own recent normal
band. It is not an account-balance forecast, financial-distress diagnosis or
automatic decision system.

## Not included

- Raw LabX transactions
- Original archive
- Real customer identifiers
- Chronological test outcomes

## Status

Final validation, UI, tests, report, presentation and portfolio workflow are
complete. The chronological test period remains locked. Unattended production
use is not approved.
