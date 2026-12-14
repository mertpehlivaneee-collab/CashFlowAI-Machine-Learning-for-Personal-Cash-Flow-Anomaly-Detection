# Threshold and Human-Review Policy

## Current operating decision

The dashboard keeps the **precision-first human-review policy** as its default.
It does not perform an automatic financial action.

At threshold `0.5744`, the final evaluation produced:

| Metric | Value |
| --- | ---: |
| Precision | 0.7944 |
| Recall | 0.4812 |
| F1 | 0.5994 |
| Balanced accuracy | 0.7086 |
| Review-queue rate | 20.57% |

Precision 0.7944 means approximately four out of five queued alerts are true
anomalies in the evaluation data. Recall 0.4812 means just under half of the
true anomalies are captured. The queue is useful for prioritized human review,
but it cannot certify that an unalerted customer is normal.

## What can be improved without changing the model

The threshold can be selected from review capacity and an explicit cost policy.
The following values come from the 700,000-row training-only threshold
calibration split. They are not a new test result.

| Review objective | Threshold | Precision | Recall | Alert rate |
| --- | ---: | ---: | ---: | ---: |
| Urgent priority queue | 0.6638 | 0.8045 | 0.2601 | 10.00% |
| Current precision-first queue | 0.5716 | 0.7518 | 0.3403 | 14.00% |
| Balanced exploratory threshold | 0.3376 | 0.5810 | 0.6012 | 32.00% |
| Broad watchlist | 0.3756 | 0.6090 | 0.5514 | 28.00% |

These calibration values differ from the final evaluation because they are
measured on a different chronological split. The default threshold remains
`0.5744` because it was selected before final evaluation and achieved 0.7944
precision there.

### Recommended non-automated workflow

1. **Priority review:** route the highest scores first. If review capacity is
   very limited, the approximately 0.66 calibration threshold raises precision
   to about 0.80 while reducing recall.
2. **Standard review:** retain the 0.5744 default for the current dashboard
   queue.
3. **Broad watchlist:** if the team explicitly accepts more false alerts, use
   a lower exploratory threshold near 0.37 to see more candidate anomalies.
4. **No automatic action:** every tier is an information-sorting aid that
   requires human interpretation.

## What would be required for automation

The current synthetic-data evaluation does not support unattended decisions.
Automation would require at least:

- an agreed cost matrix for false negatives and false positives;
- minimum precision and recall requirements for each action;
- evaluation on representative real-world or external data;
- calibration and drift monitoring after deployment;
- stable performance across customer segments and time periods;
- human override, audit logs, explanation and appeal processes;
- financial, ethical, privacy and legal review.

Using the current curve, raising recall to about 60% on calibration requires
lowering the threshold to about 0.3376, which tolerates precision near 0.58
and an alert rate near 32%. That is too permissive for automatic action.

## Model-improvement options if research reopens

Further development could test a cost-sensitive LightGBM objective, a
two-stage occurrence-plus-severity design, explicit prediction intervals or
additional information sources. These are hypotheses, not guaranteed gains.
Probabilistic recalibration was already checked and did not improve Brier score
or log loss. Any model change would require a new frozen validation design and
external validation before production claims.

## Decision for this submission

- Keep LightGBM and the existing 64-feature contract unchanged.
- Keep threshold `0.5744` as the dashboard default.
- Keep the precision-first queue as assistive human review.
- Document missed anomalies and false alerts as limitations.
- Do not claim unattended production readiness.
