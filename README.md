# CashFlowAI: Personal Cash-Flow Anomaly Detection

Personal cash-flow anomaly-risk classification using synthetic banking data.

This is the final technical project for the primary CashFlowAI repository. It
uses a customer's own recent behaviour as the reference point and produces a
human-review signal for the following week. It does not predict an exact euro
amount, account balance, overdraft or credit risk.

Current release:
[CashFlowAI v2.0 - Personal Cash-Flow Anomaly Detection](https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/releases/tag/v2.0-anomaly-detection)

## Team and assessment

- **Module:** Artificial Intelligence Group Project (`UFCE7W-18-M`), 2026-2027
- **Team number:** `TEAM_NUMBER_TO_CONFIRM` (confirm in Moodle; not present in the supplied documents)
- **Mert Pehlivan** (`@mertpehlivaneee-collab`): data engineering, quality and portfolio governance
- **Rahul Ravi** (`@RahulRavi024`): forecasting, evaluation and model assurance
- **Mekha Molly Raju** (GitHub handle to confirm): dashboard, integration and presentation readiness

The updated proposal assigns workstream leads, while all three members remain
responsible for review, responsible use and presentation. The final-delivery
plan allocates five equally weighted tasks to each member: **20 planned points
per person (33.3% each)**. This is a forward-looking delivery allocation, not a
claim about historical contribution. Actual contribution percentages for
shared artefacts and the Moodle team number must be confirmed by the team
before submission.

## Project management and process evidence

- [Final delivery plan](docs/project_management/final_delivery_plan.md)
- [Team roles and balanced allocation](docs/project_management/team_contributions.md)
- [Kanban board and timeline](docs/project_management/final_delivery_board.md)
- [Meeting-minutes template](docs/project_management/meeting_minutes/TEMPLATE.md)
- [GitHub Issues](https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/issues)
- [GitHub Milestones](https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/milestones)
- [Threshold and human-review policy](docs/THRESHOLD_AND_REVIEW_POLICY.md)

## Annotated portfolio table of contents

| Artefact | Short description | Contributors / recorded ownership |
| --- | --- | --- |
| [README](README.md) | Portfolio home, scope, team and assessment map | Team; final check: Mert |
| [Comprehensive report](docs/report/CashFlowAI_Anomaly_Comprehensive_Report.pdf) | Illustrated technical report, results and limitations | Shared technical team evidence; final editorial check: Mekha |
| [Dashboard application](01_Application/app.py) | Six-page Streamlit anomaly-review prototype | Mekha (integration lead), Mert (technical handoff), Rahul (model-output review) |
| [Model and feature schema](02_Model/) | Tuned LightGBM model and 64-feature past-only contract | Rahul (evaluation lead), Mert (data contract), Mekha (dashboard integration) |
| [Results and threshold calibration](03_Results/) | Model comparison, final metrics, thresholds and feature importance | Rahul (lead), Mert (data review), Mekha (integration review) |
| [Pseudonymized validation sample](02_Data/README.md) | Bounded 40,000-row dashboard sample; raw data excluded | Mert (data lead), Rahul (quality review) |
| [Reproduction scripts](07_Reproduction/) | Benchmark and final-model reproduction evidence | Rahul (lead), Mert (data/input review), Mekha (reproducibility review) |
| [Automated tests](tests/) | Package integrity, model/schema, sample and UI checks | Shared technical review; final run: Mert |
| [Analysis figures](docs/assets/figures/) | Model comparison, thresholds, curves and confusion matrix | Shared technical team evidence |
| [Dashboard screenshots](docs/assets/screenshots/) | Captured views of all six application pages | Mekha (lead), Mert and Rahul (review) |
| [Final presentation](docs/presentation/CashFlowAI_Final_Presentation.pptx) | Seventeen-slide anomaly-detection presentation with speaker notes | Mert, Rahul and Mekha |
| [Final delivery work plan](docs/project_management/final_delivery_plan.md) | Balanced WBS, milestones and acceptance criteria | Mert, Rahul and Mekha |
| [Academic delivery notes](docs/ACADEMIC_DELIVERY_NOTES.md) | Assessment boundary and human-action checklist | Team |

The assessment specification asks for percentage splits for shared artefacts.
The table intentionally records verified leads and shared responsibility without
inventing historical shares. The team must replace the ownership caveat with
confirmed percentages before final submission.

## Academic and technical documentation

- [Illustrated comprehensive report](docs/report/CashFlowAI_Anomaly_Comprehensive_Report.pdf)
- [Report source in Markdown](docs/report/CashFlowAI_Anomaly_Comprehensive_Report.md)
- [Analysis figures](docs/assets/figures/)
- [Dashboard screenshots](docs/assets/screenshots/)
- [Presentation context](docs/PRESENTATION_CONTEXT.md)
- [Final presentation deck](docs/presentation/CashFlowAI_Final_Presentation.pptx)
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
