# Project Management Implementation Report

## 1. Initial audit findings

| Area | Finding | Status |
| --- | --- | --- |
| Technical `main` branch | Lean runnable repository with 26 files; no project-management directory | VERIFIED |
| GitHub Projects | No project existed before this task | VERIFIED |
| Issues | 15 open final-delivery issues existed with IDs #1-#15 | VERIFIED |
| Issue ownership | Mert and Rahul assigned through verified accounts; Mekha issues unassigned but labelled `owner:mekha` | VERIFIED |
| Labels | 12 custom labels existed before alignment | VERIFIED |
| Assessment milestones | 3 existing milestones: portfolio, reflective report, presentation/viva | VERIFIED |
| Work-package representation | Issues had no WP label, project field or proposal-alignment section | GAP IDENTIFIED |
| Branches | Only `main` existed | VERIFIED |
| Pull requests | No open or historical pull requests existed | VERIFIED |
| Local project-management documentation | No project-management files existed in current remote `main`; older local evidence was available for audit context | VERIFIED |
| Meeting and review evidence | No verified historical minutes or peer-review records were supplied | REQUIRES HUMAN CONFIRMATION |
| Releases | `v2.1-lean-anomaly-detection` Latest; `v2.0` and `v1.0` historical | VERIFIED |
| GitHub CLI | Authenticated as `@mertpehlivaneee-collab`; `project` scope was initially missing and was added through device authorisation | COMPLETED AND VERIFIED |

## 2. Actions actually executed

| Action | Result | Status |
| --- | --- | --- |
| Created GitHub Project 1 named `CashFlowAI - Project Management` with the requested en dash in GitHub | https://github.com/users/mertpehlivaneee-collab/projects/1 | COMPLETED AND VERIFIED |
| Linked project to the CashFlowAI repository | Repository appears in project `repositories` connection | COMPLETED AND VERIFIED |
| Configured project fields | Status, Planned owner, Priority, Work package, Planned week or iteration, Workload points, Evidence or verification reference | COMPLETED AND VERIFIED |
| Configured Status options | Backlog, Todo, In Progress, In Review, Done, Blocked | COMPLETED AND VERIFIED |
| Configured views | `Kanban Board` board view and `Task Backlog` table view | COMPLETED AND VERIFIED |
| Imported existing issues | All 15 existing issues added; no duplicate issues created | COMPLETED AND VERIFIED |
| Populated issue project fields | All 15 items have status, owner, priority, WP, schedule, 4 points and evidence reference | COMPLETED AND VERIFIED |
| Preserved and extended issue bodies | Original objective/acceptance content preserved; proposal-alignment section appended once | COMPLETED AND VERIFIED |
| Added work-package labels | `wp:WP1` to `wp:WP5` and `wp:cross-cutting` created and attached | COMPLETED AND VERIFIED |
| Added proposal WP milestones | Five WP milestones created with week ranges and no invented calendar due dates | COMPLETED AND VERIFIED |
| Preserved existing assessment milestones | Existing milestones, due dates and issue associations retained | COMPLETED AND VERIFIED |
| Added verified collaborator | `@RahulRavi024` added to the project as Writer | COMPLETED AND VERIFIED |
| Created project-management documentation | `docs/project_management/` accessible from `main` | COMPLETED AND VERIFIED |
| Added repeatable board synchronizer | `scripts/sync_project_board.py` regenerates the Markdown Kanban snapshot | COMPLETED AND VERIFIED |
| Created dedicated branch | `docs/project-management-alignment` | COMPLETED AND VERIFIED |
| Opened and merged pull request | https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/pull/16; merge commit `d3d1351` | COMPLETED AND VERIFIED |
| Checked board for confidential information | No local paths, tokens, passwords, emails, raw archives or customer identifiers found | COMPLETED AND VERIFIED |
| Published project board | Public visibility authorised; public URL returned HTTP 200 | COMPLETED AND VERIFIED |
| Audited all 15 issues against evidence | No issue marked Done; unverified tasks left open | COMPLETED AND VERIFIED |
| Added main README navigation | Project-management guide and live board links added to `README.md` | COMPLETED AND VERIFIED |
| Verified technical package on merged `main` | `verify_package.py` PASS; automated tests 4/4 PASS | COMPLETED AND VERIFIED |

## 3. Created or updated project-management artefacts

| Artefact | Purpose |
| --- | --- |
| `docs/project_management/README.md` | Project-management guide and Data Driven Scrum operating rules |
| `docs/project_management/KANBAN_BOARD.md` | Generated snapshot of live GitHub Project 1 |
| `docs/project_management/WORK_PACKAGES.md` | WP1-WP5 mapping, ownership, schedule and evidence |
| `docs/project_management/MILESTONES.md` | Preserved assessment milestones and new WP milestones |
| `docs/project_management/TEAM_RESPONSIBILITIES.md` | Preserved roles, planned workload and access status |
| `docs/project_management/RISK_REGISTER.md` | Proposal risks, mitigations, owners and residual status |
| `docs/project_management/DECISION_LOG.md` | Verified decisions and evidence sources |
| `docs/project_management/MEETING_LOG.md` | Missing-evidence status and real meeting template |
| `docs/project_management/EXPERIMENT_LOG.md` | Verified Create -> Observe -> Analyze technical evidence |
| `docs/project_management/REVIEW_LOG.md` | Peer-review status and review template |
| `docs/project_management/EVIDENCE_INDEX.md` | Verified technical and governance evidence links |
| `scripts/sync_project_board.py` | Safe repeatable GitHub Project -> Markdown board synchronization |

No existing issue, milestone, label, branch, commit or release was deleted.

## 4. GitHub Project board

Direct URL:

https://github.com/users/mertpehlivaneee-collab/projects/1

- Linked repository:
  `mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection`
- Owner: Mert Pehlivan
- Visibility: public after sensitive-information scan and explicit owner authorisation
- Views: `Kanban Board`, `Task Backlog`
- Items: 15 existing issues
- Current status distribution: 6 Backlog, 4 Todo, 5 Blocked, 0 In Progress,
  0 In Review, 0 Done
- Public access check: HTTP 200

No issue is marked Done solely because the technical project exists.

## 5. Issues and milestones

- Issue backlog:
  https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/issues
- Milestones:
  https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/milestones
- Preserved assessment milestones:
  - #1 Portfolio - 15 Dec 2026
  - #2 Reflective report - 27 Dec 2026
  - #3 Presentation and viva - date to confirm
- Added WP milestones:
  - WP1 - Research and design (Weeks 1-2)
  - WP2 - Data preparation (Weeks 2-4)
  - WP3 - Modelling and comparison (Weeks 4-6)
  - WP4 - Evaluation and selection (Weeks 6-8)
  - WP5 - Dashboard and portfolio (Weeks 7-9)

## 6. Branch, commit and pull request

- Branch: `docs/project-management-alignment`
- Implementation commits:
  `ff22ea2230af83f65a58c401cdb795d4a95872d4`
  and `f07dbc23c8f552ea949258040fd862a487eb4f42`
- Pull request:
  https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/pull/16
- Pull request state: `MERGED`
- Merge commit: `d3d1351bcecfce4f45fabdc110670e3713c652c2`
- Reviewer requested: `@RahulRavi024` (verified teammate GitHub account)
- No peer approval was fabricated. Repository rules did not require mandatory
  review, so the authorised integration used a normal merge without bypassing
  branch protection.

## 7. Verified completed activities

- Repository and GitHub audit completed.
- GitHub Project created, configured and linked.
- Existing issues imported and mapped without duplication.
- Existing issue content and identifiers preserved.
- Planned owner, priority, WP, schedule, workload and evidence fields populated.
- Existing assessment milestones preserved.
- WP labels and WP milestones created.
- Rahul Ravi added through the verified GitHub account.
- Markdown board generated from live project data and synchronized after the
  final issue-status audit.
- Project-management documentation merged and accessible from `main`.
- Technical application, model, data, results and tests were not modified.
- Board sensitivity scan found no confidential information.
- GitHub Project 1 made public and verified with HTTP 200.
- Main README contains project-management and live board navigation links.
- Package verification and all 4 automated tests pass on merged `main`.

## 8. Activities awaiting human confirmation or review

| Activity | Status | Reason |
| --- | --- | --- |
| Genuine teammate review evidence | REQUIRES HUMAN CONFIRMATION | No reviewer action occurred; no peer approval is claimed |
| Mekha GitHub username and project access | BLOCKED | Verified username not supplied |
| Real meeting minutes and retrospective entries | REQUIRES HUMAN CONFIRMATION | No real meeting records were supplied |
| Real tutor or teammate feedback | REQUIRES HUMAN CONFIRMATION | No feedback record was supplied |
| Individual reflective reports | REQUIRES HUMAN CONFIRMATION | Must be student-authored |
| Viva rehearsal | REQUIRES HUMAN CONFIRMATION | Must be performed by the team |
| Contribution percentages | REQUIRES HUMAN CONFIRMATION | Workload points are planned values, not verified historical percentages |
| Board public visibility | COMPLETED AND VERIFIED | Public visibility authorised and verified |

## 9. Permission-related blockers

- Mekha Molly Raju has no verified GitHub username in the supplied artefacts.
- GitHub Project 1 is public. Mert is owner and Rahul has Writer access.
- The current authenticated account has the `project` scope after device
  authorisation; no token or credential is stored in the repository.

## 10. Remaining discrepancies between the proposal and GitHub

1. The proposal states that a GitHub Projects Kanban board and branches/pull
   requests support peer review. The board and review branch now exist, but
   genuine teammate review remains pending.
2. The proposal describes weekly meetings, iteration reviews and
   retrospectives. No verified historical records were provided, so only a
   factual status notice and template exist.
3. The proposal names Mekha as dashboard/integration lead. Her issues preserve
   the planned owner, but direct GitHub assignment and project access are
   blocked until a verified username is confirmed.
4. Report, presentation and image artefacts are intentionally absent from the
   lean technical `main` branch. Their editorial and rehearsal review cannot be
   verified from GitHub.
5. WP1 planning deliverables are represented by the proposal, WP1 milestone,
   risk register, decision records and issue #9 for ongoing governance. No
   artificial completed issue was created.
6. Resolved: Project 1 is public after a clean sensitivity scan and explicit
   owner authorisation. No confidential content was identified.

## 11. Recommended proposal corrections

No correction to the technical research question, anomaly definition,
methodology, work-package responsibilities or week-based schedule is required
by this implementation.

The following optional clarifications would improve governance:

- Add the official team number if required by the assessment submission.
- Confirm the final presentation date; the assessment specification contains
  an apparent year inconsistency.
- Record actual meeting/review evidence as it occurs rather than retroactively
  inventing dates.
- Confirm Mekha's GitHub username if direct issue assignment and project
  collaborator access are required.

The attached proposal was not modified.

## 12. Technical preservation confirmation

The final merged `main` adds project-management documentation, one board
synchronizer and README navigation only. It does not modify the trained model,
feature schema, dataset sample, application, evaluation results, tests,
reproduction scripts or locked test state.

Verification on merged `main`:

- `06_Validation/verify_package.py`: PASS
- `unittest discover -s tests -v`: 4/4 PASS
- Technical-file diff across PR #16: none

## 13. Final issue evidence audit

All 15 GitHub Issues remain open. No task was marked Done because each retains
at least one unverified acceptance criterion or human-review requirement.

| Issue | Project status | Evidence review result |
| --- | --- | --- |
| #1 Team metadata and homepage | Blocked | Moodle team number, Mekha username and teammate review are unverified |
| #2 Metrics and limitations narrative | Todo | Technical evidence is available; approved wording has not been recorded as reviewed |
| #3 Report editorial/visual pass | Blocked | External report is outside lean `main`; second reviewer approval is unavailable |
| #4 Data provenance and reproducibility | Todo | Sample, verification and 4/4 tests pass; genuine teammate review is absent |
| #5 Model-evaluation and leakage walkthrough | Todo | Model/evaluation evidence exists; walkthrough review is not recorded |
| #6 Streamlit demo and screenshots | Todo | Automated smoke test passes; human walkthrough and screenshot confirmation are absent |
| #7 Data-quality evidence and real decisions | Blocked | Real meeting or asynchronous process records and teammate review are absent |
| #8 Experiment log and reviewer feedback | Blocked | Technical experiment evidence exists; real reviewer feedback is absent |
| #9 Kanban, milestones and meeting records | Blocked | Board and milestones are aligned; a real meeting or coordination record is absent |
| #10 Mert reflective report | Backlog | No student-authored reflection is present |
| #11 Rahul reflective report | Backlog | No student-authored reflection is present |
| #12 Mekha reflective report | Backlog | No student-authored reflection is present |
| #13 Data/provenance viva segment | Backlog | No rehearsal or prepared viva evidence is recorded |
| #14 Model/metrics viva segment | Backlog | No rehearsal or prepared viva evidence is recorded |
| #15 Demo/project-management viva rehearsal | Backlog | No full team rehearsal is recorded |
