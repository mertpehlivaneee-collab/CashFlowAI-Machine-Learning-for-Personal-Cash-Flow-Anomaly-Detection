# Risk Register

The risks below are derived from section 7 of the updated proposal and verified
repository evidence. No historical risk-review date is invented.

| ID | Risk | Likelihood / impact | Mitigation in proposal or repository | Owner | Current status |
| --- | --- | --- | --- | --- | --- |
| R01 | Restricted data use or inappropriate exposure | Medium / High | Synthetic data only; raw data and original identifiers excluded; bounded pseudonymized sample | Mert Pehlivan | Mitigated in repository; data terms remain a project responsibility |
| R02 | Excessive data volume or memory use | High / Medium | Frozen sample, column-selective processing and bounded dashboard sample | Mert Pehlivan | Technical artefacts present; full pipeline not re-executed in this task |
| R03 | Artificial patterns or misleading real-world claims | High / High | Synthetic-data limitation stated; later validation reported separately from locked test | All members | Open; external validation remains absent |
| R04 | Sparse customer histories | Medium / Medium | Eligibility criteria and past-only feature construction described in the proposal | Mert Pehlivan | Documented; no new data profiling performed |
| R05 | Data leakage or premature test access | High / High | Chronological periods, past-only predictors and locked test period | Mert Pehlivan and Rahul Ravi | Technical evidence available; test remains locked |
| R06 | False alerts or missed anomalies | High / High | Precision-first threshold is used as a human-review policy | Rahul Ravi | Residual risk remains; recall is approximately 48% at the default review threshold |
| R07 | Dashboard or integration failure | Medium / Medium | Local Streamlit prototype and automated package/UI tests | Mekha Molly Raju | Application and tests present; clean-environment human walkthrough remains |
| R08 | Confusing model output with financial advice or account balance | Medium / High | Responsible-use and limitation statements; anomaly is not fraud, distress or balance | All members | Controlled in documentation; users still require guidance |
| R09 | Missing or unverified process evidence | Medium / High | GitHub Project, issues, milestones, evidence index and review templates | Mekha Molly Raju | Partially mitigated; real meeting and peer-review records remain missing |
| R10 | Unverified team access or identity | Medium / High | Assign only verified GitHub accounts; retain planned owner labels | Mert Pehlivan | Rahul access verified; Mekha GitHub username remains unconfirmed |
| R11 | Project visibility blocks academic review | Medium / Medium | Linked GitHub Project and repository links recorded in documentation | Mert Pehlivan | Closed on 2026-12-23: sensitive scan clean, owner authorised public visibility, public URL verified |
| R12 | Fabricated collaboration evidence | High / High | Explicit no-fabrication rule; templates only for missing records | All members | Controlled |

## Review rule

Risk statuses are updated only when a real review or new verified evidence
exists. A technical file's presence does not prove that a historical team
activity occurred.
