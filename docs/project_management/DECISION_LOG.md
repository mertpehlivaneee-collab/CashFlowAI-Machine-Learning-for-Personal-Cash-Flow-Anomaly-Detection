# Decision Log

Only decisions supported by the updated proposal or verified repository
artefacts are recorded. Historical decision dates are not invented.

| ID | Decision | Evidence | Date status |
| --- | --- | --- | --- |
| D-001 | Define an anomaly as the next-week net cash flow falling strictly outside the previous 4-week median plus or minus the previous 8-week interquartile range | Updated proposal sections 2 and 7; `02_Model/feature_schema.json`; `03_Results/final_model_summary.json` | Exact decision date not recorded in supplied artefacts |
| D-002 | Use chronological periods for training, model selection, threshold calibration and later validation, and keep the final chronological test locked | Updated proposal section 5; `03_Results/final_model_summary.json` reports `test_accessed: false` | Verified technical state; historical dates unavailable |
| D-003 | Compare logistic regression, histogram gradient boosting, CatBoost, XGBoost and LightGBM using PR-AUC as the primary model-selection metric | Updated proposal section 5; `03_Results/model_selection_metrics.csv` | Verified metrics present; historical dates unavailable |
| D-004 | Select tuned LightGBM for the final anomaly classifier | `03_Results/final_model_summary.json` identifies `selected_model: lightgbm` and lists comparison metrics | Verified artefact; historical date unavailable |
| D-005 | Use the precision-first threshold as a human-review policy rather than automatic financial action | `03_Results/final_model_summary.json` operating policy; `01_Application/app.py` | Verified technical policy |
| D-006 | Keep `main` limited to runnable technical essentials and publish lean release v2.1 | Main commit `3390425`; release `v2.1-lean-anomaly-detection` | Verified 2026-12-14 in GitHub release metadata |
| D-007 | Organise project management with GitHub Project 1, preserved assessment milestones, proposal-aligned WP labels/fields and a review branch | GitHub Project 1; issue alignment sections; project-management pull request | Implemented 2026-12-23 |
| D-008 | Merge project-management alignment and publish the project board after confirming no confidential information | Pull request #16; merge commit `d3d1351`; public Project 1 HTTP 200 | Executed 2026-12-23 |
| D-009 | Close no issue without complete verified acceptance evidence | Final 15-issue audit in the implementation report; all issues remain open | Executed 2026-12-23 |

## Decision-record rule

New entries must include the source, owner, date when the decision was actually
made, and a link to supporting evidence. Meetings and approvals are not inferred
from a code commit.
