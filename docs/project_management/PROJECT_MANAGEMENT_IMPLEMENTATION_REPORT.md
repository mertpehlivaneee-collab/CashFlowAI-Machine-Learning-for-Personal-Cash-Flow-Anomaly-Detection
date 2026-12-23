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
| Added verified collaborator | `@RahulRavi024` added to the private project as Writer | COMPLETED AND VERIFIED |
| Created project-management documentation | `docs/project_management/` on review branch | COMPLETED PENDING PR REVIEW |
| Added repeatable board synchronizer | `scripts/sync_project_board.py` regenerates the Markdown Kanban snapshot | COMPLETED AND VERIFIED |
| Created dedicated branch | `docs/project-management-alignment` | COMPLETED AND VERIFIED |
| Opened pull request | https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/pull/16 | COMPLETED AND VERIFIED |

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
- Visibility: private (GitHub default; not changed without authorisation)
- Views: `Kanban Board`, `Task Backlog`
- Items: 15 existing issues
- Current status distribution: 9 Todo, 6 Backlog, 0 In Progress, 0 In Review,
  0 Done, 0 Blocked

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
- Implementation commit:
  `ff22ea2230af83f65a58c401cdb795d4a95872d4`
- Pull request:
  https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/pull/16
- Reviewer requested: `@RahulRavi024` (verified teammate GitHub account)
- Pull request status: must remain open for genuine human review; no self-approval

## 7. Verified completed activities

- Repository and GitHub audit completed.
- GitHub Project created, configured and linked.
- Existing issues imported and mapped without duplication.
- Existing issue content and identifiers preserved.
- Planned owner, priority, WP, schedule, workload and evidence fields populated.
- Existing assessment milestones preserved.
- WP labels and WP milestones created.
- Rahul Ravi added through the verified GitHub account.
- Markdown board generated from live project data.
- Project-management documentation prepared on a non-main branch.
- Technical application, model, data, results and tests were not modified.

## 8. Activities awaiting human confirmation or review

| Activity | Status | Reason |
| --- | --- | --- |
| Pull-request review by a genuine teammate | REQUIRES HUMAN CONFIRMATION | No verified reviewer action has occurred |
| Mekha GitHub username and project access | BLOCKED | Verified username not supplied |
| Real meeting minutes and retrospective entries | REQUIRES HUMAN CONFIRMATION | No real meeting records were supplied |
| Real tutor or teammate feedback | REQUIRES HUMAN CONFIRMATION | No feedback record was supplied |
| Individual reflective reports | REQUIRES HUMAN CONFIRMATION | Must be student-authored |
| Viva rehearsal | REQUIRES HUMAN CONFIRMATION | Must be performed by the team |
| Contribution percentages | REQUIRES HUMAN CONFIRMATION | Workload points are planned values, not verified historical percentages |
| Board visibility for external academic review | BLOCKED | Board is private; visibility was not changed without authorisation |

## 9. Permission-related blockers

- Mekha Molly Raju has no verified GitHub username in the supplied artefacts.
- GitHub Project 1 remains private. Mert is owner and Rahul has Writer access.
  Public visibility would require explicit owner authorisation.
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
6. The project board is private while the repository is public. Changing
   visibility requires human authorisation.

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
- Confirm Mekha's GitHub username if she is expected to access the private
  project board directly.

The attached proposal was not modified.

## 12. Technical preservation confirmation

This task adds project-management documentation and a board synchronizer only.
It does not modify the trained model, feature schema, dataset sample,
application, evaluation results, tests, reproduction scripts or locked test
state.

All technical files remain on the unchanged `main` commit until the
project-management pull request is reviewed.
