# CashFlowAI: Personal Cash-Flow Anomaly Detection

Personal cash-flow anomaly-risk classification using synthetic banking data.

This is the final technical project for the primary CashFlowAI repository. It
uses a customer's own recent behaviour as the reference point and produces a
human-review signal for the following week. It does not predict an exact euro
amount, account balance, overdraft or credit risk.

## Academic and technical documentation

- [Illustrated comprehensive report](docs/report/CashFlowAI_Anomaly_Comprehensive_Report.pdf)
- [Report source in Markdown](docs/report/CashFlowAI_Anomaly_Comprehensive_Report.md)
- [Analysis figures](docs/assets/figures/)
- [Dashboard screenshots](docs/assets/screenshots/)
- [Presentation context](docs/PRESENTATION_CONTEXT.md)
- [Academic delivery notes](docs/ACADEMIC_DELIVERY_NOTES.md)

## Research question

How accurately can machine-learning models identify whether an individual bank
customer's next-week net bank-transaction cash flow will fall outside that
customer's recent normal range, compared with simple baselines?

## Event definition

At forecast origin week `t`:

```text
normal range =
    rolling_4_median_net_cash_flow +/- rolling_8_week_IQR
```

The target for week `t + 1` is `1` when actual net cash flow is strictly outside
that range and `0` otherwise.

The four-week median represents the customer's recent typical net flow. The
eight-week interquartile range represents how variable that customer has recently
been. A week is flagged when it moves farther than that variability allows in
either direction. The event is therefore two-sided: unusually high and unusually
low net flows are both relevant. This is an anomaly-review signal, not evidence
of insufficient balance or financial distress.

## Selected model

Tuned LightGBM won the non-deep-learning comparison:

| Model | ROC-AUC | PR-AUC |
| --- | ---: | ---: |
| LightGBM | 0.8181 | 0.7011 |
| XGBoost | 0.8160 | 0.6992 |
| HistGradientBoosting | 0.8128 | 0.6921 |
| CatBoost | 0.8090 | 0.6867 |
| Logistic regression | 0.7692 | 0.6021 |

After full training and threshold calibration, final evaluation produced:

- ROC-AUC: **0.8342**
- PR-AUC: **0.7545**
- Balanced accuracy: **0.7446**
- Precision: **0.5638**
- Recall: **0.8122**
- F1: **0.6656**

These metrics describe the balanced-F1 threshold. The dashboard defaults to a
more conservative precision-first review policy:

- Threshold: **0.5744**
- Precision: **0.7944**
- Recall: **0.4812**
- Alert rate: **0.2057**

The precision-first threshold is intended for a human-review queue. It reduces
false alerts but does not catch every unusual week.

## Operating status

- Prototype and dashboard demonstration: ready.
- Human-review queue: operational policy implemented.
- Unattended production or automated financial decisions: not approved.

The model was developed on synthetic data and has not passed real-world external
validation. The chronological test outcomes remain locked.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\01_Application\run_dashboard.ps1 -Python .\.venv\Scripts\python.exe
```

Run the dependency-light integrity and UI test suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Limitations

Synthetic data only. An anomaly is not proof of financial distress, an
overdraft, insufficient balance, poor creditworthiness or eligibility for a
financial product. The academic test period remains locked.
