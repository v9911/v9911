#!/usr/bin/env python3
"""Choose one rotating improvement focus from ROADMAP-1000.md for today's dashboard run."""
from datetime import date
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "ROADMAP-1000.md"
OUTPUT = ROOT / "data" / "daily-focus.md"

tasks = []
for line in ROADMAP.read_text(encoding="utf-8").splitlines():
    match = re.match(r"- \[ \] \*\*(\d{4})\*\* (.+)$", line)
    if match:
        tasks.append((match.group(1), match.group(2)))

if not tasks:
    raise SystemExit("No unchecked roadmap tasks found.")

today = date.today()
index = (today - date(2026, 1, 1)).days % len(tasks)
task_id, task_text = tasks[index]
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(
    "# Daily improvement focus\n\n"
    f"- **Date:** {today.isoformat()}\n"
    f"- **Backlog item:** {task_id}\n"
    f"- **Suggested task:** {task_text}\n\n"
    "> This is a task selection and tracking commit, not an implementation commit. "
    "A developer or separately configured coding agent must carry out and validate the improvement.\n",
    encoding="utf-8",
)
print(f"Selected backlog task {task_id} for {today.isoformat()}")
