# CashFlowAI Personal Cash-Flow Anomaly Detection

## Executive summary

This project predicts whether an individual customer's next week will be
materially different from that customer's recent behaviour. It does not predict
an exact euro amount and it does not determine whether the customer is in
financial difficulty.

The selected tuned LightGBM model reaches ROC-AUC **0.8342**
and PR-AUC **0.7545** on 800,000 later-validation
customer-week rows. The dashboard defaults to a conservative precision-first
review threshold with final precision **0.7944**,
recall **0.4812** and alert rate
**20.57%**.

Technical implementation and UI are complete. The chronological test period is
still closed. The proposal and portfolio must not claim tutor approval for the
problem change unless that approval exists.

## What the event means

For customer week `t`:

```text
recent typical cash flow = median of the previous four weekly net values
recent normal variability = interquartile range of the previous eight weeks
lower bound = recent typical cash flow - recent variability
upper bound = recent typical cash flow + recent variability
```

For target week `t + 1`:

```text
anomaly = actual net cash flow < lower bound
          or actual net cash flow > upper bound
```

### Plain-language example

If the recent median net flow is EUR 100 and the recent IQR is EUR 250, the
normal band is EUR -150 to EUR 350. A next-week value of EUR 500 or EUR -300 is
anomalous. The first is unusually positive and the second unusually negative.

### Why it has value

The model creates a short list of customer-weeks whose behaviour is unusual
relative to that customer's own history. A bank or analyst can review those
cases, investigate data or service issues, or contact the customer through an
approved process. It is an assistive early-warning tool.

It does not prove:

- low account balance;
- overdraft;
- financial distress;
- credit risk;
- fraud;
- that an automatic financial action should be taken.

## Data and sample

- Synthetic LabX bank-transaction data.
- 100,000-customer frozen research sample.
- 64 past-only predictors.
- Fit origins 7-59.
- Model-selection origins 60-71.
- Final training origins 7-71.
- Threshold calibration origins 73-79.
- Final evaluation origins 80-87.
- Evaluation rows: **800,000**.

The project package contains a pseudonymized 40,000-row validation sample in
`02_Data/validation_sample.parquet`. Original customer identifiers and the raw
archive are excluded.

`customers.parquet` was used for Private-customer eligibility.
`transactions.parquet` was used to derive weekly credit, debit and net cash
flow. The other financial-product Parquet files were not used and do not
require conversion or joining for this project.

## Model comparison and optimization

Twelve Optuna trials optimized LightGBM PR-AUC. Five non-deep-learning model
families were compared on identical model-selection rows.

| Model | ROC-AUC | PR-AUC | Balanced accuracy | F1 |
| --- | ---: | ---: | ---: | ---: |
| lightgbm | 0.8181 | 0.7011 | 0.6905 | 0.5574 |
| xgboost | 0.8160 | 0.6992 | 0.6901 | 0.5566 |
| hist_gradient_boosting | 0.8128 | 0.6921 | 0.6881 | 0.5533 |
| catboost | 0.8090 | 0.6867 | 0.6794 | 0.5364 |
| logistic_regression | 0.7692 | 0.6021 | 0.6423 | 0.4672 |

LightGBM was the best model by the predeclared primary metric, PR-AUC.

## Final metrics

| Metric | Value |
| --- | ---: |
| Evaluation rows | 800,000 |
| Anomaly prevalence | 33.9507% |
| ROC-AUC | 0.8342 |
| PR-AUC | 0.7545 |
| PR-AUC lift over prevalence | 0.4150 |
| Brier score | 0.1494 |
| Balanced accuracy | 0.7446 |
| Precision | 0.5638 |
| Recall | 0.8122 |
| F1 | 0.6656 |

## Metric interpretation

- **ROC-AUC**: probability that a random anomaly receives a higher risk score
  than a random normal week. 0.834 indicates good ranking discrimination.
- **PR-AUC**: precision-recall performance for the rarer anomaly class. At
  0.754 it is well above the 0.339 prevalence baseline.
- **Brier score**: squared probability error. Lower is better.
- **Precision**: share of alerts that are real anomalies.
- **Recall**: share of real anomalies detected.
- **Balanced accuracy**: average recall across normal and anomaly classes.
- **F1**: harmonic mean of precision and recall.

## Balanced versus operational threshold

| Policy | Threshold | Precision | Recall | Alert rate |
| --- | ---: | ---: | ---: | ---: |
| Balanced F1 | 0.2488 | 0.5638 | 0.8122 | 33.95% |
| Precision-first review | 0.5744 | 0.7944 | 0.4812 | 20.57% |

The balanced threshold creates many false alerts. The precision-first threshold
is safer for a human-review queue but misses approximately half of anomalous
weeks.

## UI

The Streamlit dashboard includes:

1. Overview with operational metrics.
2. Risk Queue with adjustable threshold and downloadable alerts.
3. Customer Explorer with risk trends and the recent normal band.
4. Model Performance with threshold calibration and feature importance.
5. Batch Scoring for model-ready 64-feature CSV files.
6. Methodology and responsible-use guidance.

The cleaned export was checked with four automated tests. All passed: manifest
and SHA-256 integrity, model/schema/threshold consistency, bounded pseudonymized
sample integrity, and a six-page Streamlit smoke test with zero exceptions.

## Reproducibility

```powershell
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -r ./requirements.txt
./01_Application/run_dashboard.ps1 -Python ./.venv/Scripts/python.exe
```

The model, schema, sample input, pseudonymized dashboard sample, metrics and
verification script are included. Run the automated checks with:

```powershell
./.venv/Scripts/python.exe -m unittest discover -s tests -v
```

## Operational readiness

**Prototype/demo readiness: PASS.**

**Unattended production readiness: NOT APPROVED.**

Reasons:

- synthetic data only;
- precision-first policy misses material anomalies;
- false positives remain;
- no real customer contact or financial action should be automated;
- test-period outcomes remain locked;
- external validation and human review are required.

## Assessment gaps requiring human confirmation

The technical product is strong, but the full academic assessment is not
automatically complete:

- the submitted original proposal describes SME cash-flow forecasting;
- later personal and anomaly formulations require tutor confirmation;
- team number and verified contribution percentages are required;
- process evidence such as meeting minutes, Kanban/Gantt and feedback records
  must be present;
- an individual reflective report must be student-authored;
- presentation/viva materials are required for the 30% assessment element;
- the assessment PDF's presentation date says 5 January 2026 despite the
  2026-2027 academic year, so the date needs module-leader confirmation;
- the Moodle screenshot for “Product Proposal (Individual)” is not listed in
  the attached UFCE7W assessment specification and appears to be a separate
  activity, but it should still be confirmed with the course leader.

## Final decision

The anomaly project is suitable to replace the old next-week prediction project
as the technical repository product after the approved GitHub migration. The
technical package is complete and reproducible; assessment submission requires
the human items above.
