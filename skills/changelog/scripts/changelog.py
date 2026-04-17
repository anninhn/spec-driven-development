#!/usr/bin/env python3
"""Generate or update CHANGELOG.md from git commit history."""
import subprocess
import sys
import os
from collections import defaultdict

CHANGELOG_FILE = "CHANGELOG.md"


def get_commits():
    """Get all commits as (date, subject) tuples, newest first."""
    result = subprocess.run(
        ["git", "log", "--pretty=format:%ad%n%s", "--date=short"],
        capture_output=True,
        text=True,
        check=True,
    )
    lines = result.stdout.strip().split("\n")
    commits = []
    for i in range(0, len(lines), 2):
        if i + 1 < len(lines):
            commits.append((lines[i], lines[i + 1]))
    return commits


def get_last_recorded_date():
    """Find the newest date heading in the existing CHANGELOG.md."""
    if not os.path.exists(CHANGELOG_FILE):
        return None
    with open(CHANGELOG_FILE) as f:
        for line in f:
            if line.startswith("## "):
                return line.strip().lstrip("## ").strip()
    return None


def main():
    if not os.path.exists(".git"):
        print(
            "Error: not a git repository. Run from the project root.",
            file=sys.stderr,
        )
        sys.exit(1)

    commits = get_commits()
    if not commits:
        print("No commits found.")
        return

    last_date = get_last_recorded_date()

    if last_date:
        filtered = [(d, s) for d, s in commits if d > last_date]
        if not filtered:
            print("No new commits since last changelog update.")
            return

        commits_by_date = defaultdict(list)
        for date, subject in filtered:
            commits_by_date[date].append(subject)

        new_section = ""
        for date in sorted(commits_by_date.keys(), reverse=True):
            new_section += f"\n## {date}\n"
            for subject in commits_by_date[date]:
                new_section += f"- {subject}"
            new_section += "\n"

        with open(CHANGELOG_FILE) as f:
            existing = f.read()

        header = "# Changelog\n"
        if existing.startswith(header):
            updated = header + new_section + existing[len(header) :]
        else:
            updated = header + new_section + existing

        with open(CHANGELOG_FILE, "w") as f:
            f.write(updated)

        print(f"Updated CHANGELOG.md with {len(filtered)} new commits.")
    else:
        commits_by_date = defaultdict(list)
        for date, subject in commits:
            commits_by_date[date].append(subject)

        lines = ["# Changelog\n"]
        for date in sorted(commits_by_date.keys(), reverse=True):
            lines.append(f"\n## {date}\n")
            for subject in commits_by_date[date]:
                lines.append(f"- {subject}")
            lines.append("")

        with open(CHANGELOG_FILE, "w") as f:
            f.write("\n".join(lines))

        print(f"Created CHANGELOG.md with {len(commits)} commits.")


if __name__ == "__main__":
    main()
