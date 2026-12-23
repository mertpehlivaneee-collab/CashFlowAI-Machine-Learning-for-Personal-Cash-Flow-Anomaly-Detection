#!/usr/bin/env python3
"""Render a Markdown Kanban snapshot from the live CashFlowAI GitHub Project."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "docs/project_management/KANBAN_BOARD.md"
PROJECT_OWNER = "mertpehlivaneee-collab"
PROJECT_NUMBER = "1"
START_MARKER = "<!-- GITHUB_PROJECT_BOARD:START -->"
END_MARKER = "<!-- GITHUB_PROJECT_BOARD:END -->"
STATUS_ORDER = (
    "Backlog",
    "Todo",
    "In Progress",
    "In Review",
    "Done",
    "Blocked",
)


def run_gh(args: list[str]) -> str:
    result = subprocess.run(
        ["gh", *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(detail or "gh command failed")
    return result.stdout


def load_project_items() -> list[dict[str, Any]]:
    output = run_gh(
        [
            "project",
            "item-list",
            PROJECT_NUMBER,
            "--owner",
            PROJECT_OWNER,
            "--limit",
            "100",
            "--format",
            "json",
        ]
    )
    payload = json.loads(output)
    return list(payload.get("items", []))


def item_number(item: dict[str, Any]) -> int:
    content = item.get("content") or {}
    return int(content.get("number", 10_000))


def cell(value: Any) -> str:
    text = str(value or "").replace("|", "\\|").replace("\n", " ").strip()
    return text or "-"


def render_board(items: list[dict[str, Any]]) -> str:
    lines = [
        f"Source: https://github.com/users/{PROJECT_OWNER}/projects/{PROJECT_NUMBER}",
        "",
        "Status is read only from GitHub Project items. Empty columns mean that",
        "no issue has that status; completion is never inferred.",
        "",
    ]
    for status in STATUS_ORDER:
        group = sorted(
            [item for item in items if (item.get("status") or "") == status],
            key=item_number,
        )
        lines.extend([f"## {status} ({len(group)})", ""])
        if not group:
            lines.extend(["_No issues._", ""])
            continue
        lines.extend(
            [
                "| Issue | Title | Planned owner | Work package | Planned week | Points | Milestone |",
                "| --- | --- | --- | --- | --- | ---: | --- |",
            ]
        )
        for item in group:
            content = item.get("content") or {}
            number = content.get("number")
            title = content.get("title") or item.get("title")
            url = content.get("url") or ""
            issue = f"[#{number}]({url})" if number and url else cell(number)
            milestone = item.get("milestone") or {}
            milestone_title = (
                milestone.get("title", "") if isinstance(milestone, dict) else milestone
            )
            lines.append(
                "| "
                + " | ".join(
                    [
                        issue,
                        cell(title),
                        cell(item.get("planned owner")),
                        cell(item.get("work package")),
                        cell(item.get("planned week or iteration")),
                        cell(item.get("workload points")),
                        cell(milestone_title),
                    ]
                )
                + " |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def replace_generated_block(document: str, generated: str) -> str:
    if START_MARKER not in document or END_MARKER not in document:
        raise ValueError("Kanban document is missing generation markers")
    before, rest = document.split(START_MARKER, 1)
    _, after = rest.split(END_MARKER, 1)
    return before + START_MARKER + "\n" + generated + END_MARKER + after


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Replace the generated block in the output Markdown file",
    )
    args = parser.parse_args(argv)
    items = load_project_items()
    generated = render_board(items)
    if not args.apply:
        print(generated, end="")
        return 0
    document = args.output.read_text(encoding="utf-8")
    updated = replace_generated_block(document, generated)
    args.output.write_text(updated, encoding="utf-8", newline="\n")
    print(f"UPDATED {args.output} ({len(items)} items)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
