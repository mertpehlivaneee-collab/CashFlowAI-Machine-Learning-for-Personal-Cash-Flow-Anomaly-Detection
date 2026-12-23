# CashFlowAI: Personal Cash-Flow Anomaly Detection

Runnable academic machine-learning prototype for personal next-week bank
transaction cash-flow anomaly detection.

Current release:
[CashFlowAI v2.1 - Lean Anomaly Detection Package](https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/releases/tag/v2.1-lean-anomaly-detection)

This repository intentionally contains only runnable source code, dependencies,
model artefacts, a bounded pseudonymized sample, evaluation metadata,
verification code and tests.

## Project management

- [Project management guide and evidence](docs/project_management/README.md)
- [Live GitHub Project board](https://github.com/users/mertpehlivaneee-collab/projects/1)

## Research question

How accurately can machine-learning models identify whether an individual bank
customer's next-week net bank-transaction cash flow will fall outside that
customer's recent normal range, compared with simple baselines?

## Event definition

At forecast origin week `t`:

```text
normal range =
    rolling_4_median_net_cash_flow +/- rolling_8_week_IQR

anomaly =
    target net cash flow is below the lower bound
    or
    target net cash flow is above the upper bound
```

The event is two-sided. It is an anomaly-review signal, not an account-balance
forecast, financial-distress diagnosis or automatic financial decision.

## Model and results

The selected model is a tuned LightGBM binary classifier with 64 past-only
predictors. It was compared with XGBoost, CatBoost, HistGradientBoosting and
logistic regression.

Later-validation evaluation:

- Rows: 800,000
- Anomaly prevalence: 33.95%
- ROC-AUC: 0.8342
- PR-AUC: 0.7545
- Brier score: 0.1494

Default precision-first human-review policy:

- Threshold: 0.5744
- Precision: 0.7944
- Recall: 0.4812
- Review-queue rate: 20.57%

This policy reduces false-alert volume but misses about half of true anomalies.
Unattended production use and automatic financial decisions are not approved.

## Repository contents

- `01_Application/` - Streamlit dashboard and local data helpers
- `02_Data/` - 40,000-row pseudonymized dashboard sample
- `02_Model/` - LightGBM model, 64-feature schema and sample model input
- `03_Results/` - model comparison, metrics, calibration and feature importance
- `06_Validation/` - package integrity verification
- `07_Reproduction/` - benchmark and final-model reproduction code
- `tests/` - package integrity, model/schema, sample and UI tests
- `requirements.txt` - pinned runtime dependencies

Raw LabX data, archives and original customer identifiers are not included.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\01_Application\run_dashboard.ps1 -Python .\.venv\Scripts\python.exe
```

## Verification

```powershell
.\.venv\Scripts\python.exe -B .\06_Validation\verify_package.py
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
```

## Dependencies

Dependencies are pinned in `requirements.txt`:

- Python 3.14 compatible scientific stack
- Streamlit and Plotly for the dashboard
- LightGBM and scikit-learn for modelling
- XGBoost, CatBoost and Optuna for reproduction and comparison
- PyArrow for Parquet access
- Matplotlib for reproducible analysis outputs

## Limitations

The dataset is synthetic. The chronological test period remains locked. This
prototype is suitable for academic demonstration and assistive human review,
not production deployment or financial advice.
