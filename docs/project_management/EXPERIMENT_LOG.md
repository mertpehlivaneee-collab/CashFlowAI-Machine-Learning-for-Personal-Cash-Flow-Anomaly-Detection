# Experiment Log

This log records verified technical evidence already present in the repository.
It does not invent historical experiment dates, meeting decisions or reviewer
feedback.

## Create -> Observe -> Analyze record

| Stage | Model selection | Threshold calibration | Final later validation |
| --- | --- | --- | --- |
| Proposed activity | Compare five supervised classifiers on identical chronological selection data | Calibrate review policy on a separate chronological calibration period | Evaluate selected model on a later validation period while keeping the final test locked |
| Evidence | `03_Results/model_selection_metrics.csv` | `03_Results/threshold_calibration.csv` | `03_Results/final_model_summary.json` |
| Observed result | LightGBM had the highest PR-AUC: 0.7011, ahead of XGBoost 0.6992, HistGradientBoosting 0.6921, CatBoost 0.6867 and logistic regression 0.6021 | Precision-first policy selected threshold 0.57435 with target calibration precision 0.75 | ROC-AUC 0.8342; PR-AUC 0.7545; Brier 0.1494; precision 0.7944 and recall 0.4812 at the review threshold |
| Analysis | LightGBM selected by the predefined primary metric | Balanced-F1 threshold produced too many alerts for the intended human-review workflow | The policy is suitable for a review queue, not unattended production use |

## Model comparison evidence

Selection rows: 1,200,000.

| Model | ROC-AUC | PR-AUC | F1 at 0.5 |
| --- | ---: | ---: | ---: |
| LightGBM | 0.8181 | 0.7011 | 0.5574 |
| XGBoost | 0.8160 | 0.6992 | 0.5566 |
| HistGradientBoosting | 0.8128 | 0.6921 | 0.5533 |
| CatBoost | 0.8090 | 0.6867 | 0.5364 |
| Logistic regression | 0.7692 | 0.6021 | 0.4672 |

## Final later-validation evidence

- Rows: 800,000
- Anomaly prevalence: 0.3395075
- ROC-AUC: 0.8341525
- PR-AUC: 0.7544666
- Brier score: 0.1494194
- Balanced-threshold F1: 0.6655795
- Precision-first threshold: 0.5743500
- Precision-first precision: 0.7944167
- Precision-first recall: 0.4812228
- Review-queue rate: 0.2056588
- Final test period accessed: false

## Evidence limitation

Experiment dates and historical reviewer feedback are not recorded in the
supplied repository evidence. Exact dates must not be inferred from file
timestamps.
