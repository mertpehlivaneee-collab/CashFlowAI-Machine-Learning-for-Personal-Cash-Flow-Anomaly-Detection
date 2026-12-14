# ChatGPT Presentation Context

## Project title

CashFlowAI: Personal Cash-Flow Anomaly Detection

## Problem

The model predicts whether a customer's next-week net bank-transaction cash
flow will fall outside the customer's recent normal range:

`abs(target_net_eur - rolling_4_median_eur) > rolling_8_iqr_eur`

The range is the previous four-week median plus/minus the previous eight-week
interquartile range. The event is two-sided.

## Selected model

Tuned LightGBM binary classifier with 64 past-only predictors. It was selected
by PR-AUC after 12 Optuna trials and comparison with XGBoost, CatBoost,
HistGradientBoosting and logistic regression.

## Final metrics

- Evaluation rows: 800,000
- Anomaly prevalence: 33.95075%
- ROC-AUC: 0.8341525447
- PR-AUC: 0.7544665966
- Brier score: 0.1494194346
- Balanced accuracy at F1 threshold: 0.7445990078
- Precision at balanced-F1 threshold: 0.5637837050
- Recall at balanced-F1 threshold: 0.8122353704
- F1 at balanced-F1 threshold: 0.6655795325

## Default operating policy

Precision-first threshold: 0.5743500227

- Final evaluation precision: 0.7944167219
- Final evaluation recall: 0.4812228007
- Final F1: 0.5993722099
- Final balanced accuracy: 0.7086049809
- Review-queue rate: 20.565875%

Use this as a human-review queue. It is not an automatic financial decision.

## UI

Pages: Overview, Risk Queue, Customer Explorer, Model Performance, Batch
Scoring and Methodology.

## Included files

- Complete runnable project
- Model and feature schema
- Pseudonymized 40,000-row validation sample
- Metrics, model comparison and threshold calibration
- Comprehensive report
- Analysis figures
- UI screenshots

## Major limitations

- Synthetic data only.
- An anomaly is not financial distress or insufficient balance.
- The chronological test period remains locked.
- Precision-first policy misses about half of anomalous weeks.
- Batch scoring requires model-ready 64-feature input, not raw bank records.
- Assessment proposal/approval and human-authored portfolio evidence still
  require confirmation.
