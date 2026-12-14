#!/usr/bin/env python3
"""Create labels, milestones and issues from the final-delivery backlog manifest."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "docs/project_management/github_backlog.json"


def run_gh(args: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["gh", *args],
        check=False,
        text=True,
        capture_output=capture,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() if result.stderr else "gh command failed"
        raise RuntimeError(detail)
    return result


def gh_json(args: list[str]) -> Any:
    result = run_gh(args, capture=True)
    return json.loads(result.stdout)


def build_issue_body(task: dict[str, Any]) -> str:
    lines = [
        f"<!-- cashflowai-backlog-id: {task['id']} -->",
        "",
        "## Assessment evidence",
        "",
        f"- Deliverable: {task['assessment']}",
        f"- Planned owner: {task['owner_display']}",
        f"- Equal-plan weight: {task['points']} points",
        f"- Milestone: {task['milestone']}",
        "",
        "## Objective",
        "",
        task["objective"],
        "",
        "## Acceptance criteria",
        "",
    ]
    lines.extend(f"- [ ] {item}" for item in task["acceptance"])
    lines.extend(
        [
            "",
            "## Evidence and contribution rule",
            "",
            "Close this issue only when the evidence exists and a second teammate has reviewed it. "
            "Do not rewrite Git authorship, invent meetings or claim unverified contribution percentages.",
            "",
        ]
    )
    return "\n".join(lines)


def ensure_label(repo: str, label: dict[str, str], *, apply: bool) -> bool:
    args = [
        "label",
        "create",
        label["name"],
        "--color",
        label["color"],
        "--description",
        label["description"],
        "--force",
        "-R",
        repo,
    ]
    if apply:
        run_gh(args)
    return True


def ensure_milestone(repo: str, milestone: dict[str, Any], existing: set[str], *, apply: bool) -> bool:
    title = milestone["title"]
    if title in existing:
        return False
    if apply:
        args = [
            "api",
            "--method",
            "POST",
            f"repos/{repo}/milestones",
            "-f",
            f"title={title}",
            "-f",
            f"description={milestone['description']}",
        ]
        if milestone.get("due_on"):
            args.extend(["-f", f"due_on={milestone['due_on']}"])
        run_gh(args)
    return True


def ensure_issue(
    repo: str,
    task: dict[str, Any],
    existing_by_marker: dict[str, int],
    *,
    apply: bool,
) -> int | None:
    marker = f"<!-- cashflowai-backlog-id: {task['id']} -->"
    if marker in existing_by_marker:
        return existing_by_marker[marker]
    if not apply:
        return None
    args = [
        "issue",
        "create",
        "-R",
        repo,
        "--title",
        task["title"],
        "--body",
        build_issue_body(task),
        "--milestone",
        task["milestone"],
    ]
    for label in task["labels"]:
        args.extend(["--label", label])
    if task.get("assignee"):
        args.extend(["--assignee", task["assignee"]])
    result = run_gh(args, capture=True)
    return int(result.stdout.strip().rsplit("/", 1)[-1])


def validate_manifest(manifest: dict[str, Any]) -> None:
    tasks = manifest["tasks"]
    ids = [task["id"] for task in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("Task IDs must be unique")
    points: dict[str, int] = {}
    counts: dict[str, int] = {}
    for task in tasks:
        points[task["owner"]] = points.get(task["owner"], 0) + int(task["points"])
        counts[task["owner"]] = counts.get(task["owner"], 0) + 1
    if len(tasks) != 15 or counts != {"mert": 5, "rahul": 5, "mekha": 5}:
        raise ValueError(f"Expected five tasks per owner, got {counts}")
    if points != {"mert": 20, "rahul": 20, "mekha": 20}:
        raise ValueError(f"Expected equal 20-point allocation, got {points}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--repo", default=None)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Create or update GitHub labels, milestones and missing issues",
    )
    args = parser.parse_args(argv)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    validate_manifest(manifest)
    repo = args.repo or manifest["repository"]
    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"{mode}: {repo}")

    for label in manifest["labels"]:
        ensure_label(repo, label, apply=args.apply)
        print(f"LABEL {label['name']}")

    remote_milestones = gh_json(
        ["api", f"repos/{repo}/milestones?state=all&per_page=100"]
    )
    existing_milestones = {item["title"] for item in remote_milestones}
    for milestone in manifest["milestones"]:
        action = ensure_milestone(
            repo,
            milestone,
            existing_milestones,
            apply=args.apply,
        )
        print(f"MILESTONE {'CREATE' if action else 'EXISTS'} {milestone['title']}")

    remote_issues = gh_json(
        [
            "issue",
            "list",
            "-R",
            repo,
            "--state",
            "all",
            "--limit",
            "500",
            "--json",
            "number,title,body",
        ]
    )
    existing_by_marker: dict[str, int] = {}
    for issue in remote_issues:
        body = issue.get("body") or ""
        for task in manifest["tasks"]:
            marker = f"<!-- cashflowai-backlog-id: {task['id']} -->"
            if marker in body:
                existing_by_marker[marker] = int(issue["number"])

    for task in manifest["tasks"]:
        marker = f"<!-- cashflowai-backlog-id: {task['id']} -->"
        existed = marker in existing_by_marker
        number = ensure_issue(
            repo,
            task,
            existing_by_marker,
            apply=args.apply,
        )
        suffix = f"#{number}" if number is not None else ""
        print(f"ISSUE {'EXISTS' if existed else 'CREATE'} {task['id']} {suffix}".rstrip())

    if not args.apply:
        print("DRY-RUN COMPLETE: no GitHub changes were made")
    else:
        print("APPLY COMPLETE: backlog synchronized")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
