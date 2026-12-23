# CashFlowAI Project Management

This directory contains the project-management evidence and operating guide for
**CashFlowAI: Personal Cash-Flow Anomaly Detection**.

The technical implementation is unchanged. Project-management additions are
kept on the `docs/project-management-alignment` branch for review through a
pull request.

## Live sources of truth

- GitHub Project: https://github.com/users/mertpehlivaneee-collab/projects/1
- Repository: https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection
- Issues: https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/issues
- Milestones: https://github.com/mertpehlivaneee-collab/CashFlowAI-Machine-Learning-for-Personal-Cash-Flow-Anomaly-Detection/milestones

GitHub Issues and the linked GitHub Project are authoritative for live task
status. `KANBAN_BOARD.md` is a generated Markdown snapshot.

## Data Driven Scrum workflow

Each iteration follows the methodology stated in the updated proposal:

1. **Create:** select an issue, implement the artefact and record the commit or
   evidence location.
2. **Observe:** inspect outputs, tests, metrics, links and review results.
3. **Analyze:** record the finding, limitation, decision and next action.

The workflow is represented by:

- GitHub Issues for objectives, owners, acceptance criteria and evidence.
- GitHub Milestones for assessment deadlines and work-package schedule
  traceability.
- GitHub Project fields for status, planned owner, priority, work package,
  planned week or iteration, workload points and evidence reference.
- Pull requests and review records for changes that require human review.

Planned methodology is not evidence that an activity occurred. Real meetings,
peer reviews and retrospective records must be added when they occur.

## Project-management index

| Document | Purpose |
| --- | --- |
| [KANBAN_BOARD.md](KANBAN_BOARD.md) | Snapshot of the live GitHub Project board |
| [WORK_PACKAGES.md](WORK_PACKAGES.md) | WP1-WP5 ownership, schedule and outputs |
| [MILESTONES.md](MILESTONES.md) | Assessment milestones and proposal work-package milestones |
| [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md) | Preserved roles, planned load and access status |
| [RISK_REGISTER.md](RISK_REGISTER.md) | Proposal risks, mitigations and residual status |
| [DECISION_LOG.md](DECISION_LOG.md) | Verified project decisions and evidence |
| [MEETING_LOG.md](MEETING_LOG.md) | Meeting-record status and real-entry template |
| [EXPERIMENT_LOG.md](EXPERIMENT_LOG.md) | Verified Create-Observe-Analyze technical evidence |
| [REVIEW_LOG.md](REVIEW_LOG.md) | Peer-review status and template |
| [EVIDENCE_INDEX.md](EVIDENCE_INDEX.md) | Links to verified technical and governance evidence |
| [PROJECT_MANAGEMENT_IMPLEMENTATION_REPORT.md](PROJECT_MANAGEMENT_IMPLEMENTATION_REPORT.md) | Audit, executed actions and final verification |

## Status and evidence rules

- `Backlog`: planned but not currently active.
- `Todo`: ready for the planned owner to start.
- `In Progress`: actively being worked on, supported by current evidence.
- `In Review`: deliverable ready for a real teammate review.
- `Done`: completed and verified with evidence.
- `Blocked`: waiting for human confirmation, permission or another dependency.

Workload points represent balanced planning, not verified contribution
percentages. No historical meeting, review, date or contribution is invented.

## Synchronizing the Markdown board

Run the read-only preview first:

```powershell
.\.venv\Scripts\python.exe .\scripts\sync_project_board.py
```

Update the Markdown snapshot from GitHub Project 1:

```powershell
.\.venv\Scripts\python.exe .\scripts\sync_project_board.py --apply
```

GitHub Projects access requires the `project` scope for `gh`.
