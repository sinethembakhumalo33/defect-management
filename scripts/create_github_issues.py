#!/usr/bin/env python3
"""Create the GitHub Issues board from registers/defects.csv.

Creates status/severity/priority labels, then files one GitHub
issue per defect (skipping rows that already have a github_issue
number) and writes the issue numbers back into the register.

Run from the project root (gh must be authenticated):
    python3 scripts/create_github_issues.py
"""
import csv
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTER = ROOT / "registers" / "defects.csv"
REPO = "sinethembakhumalo33/defect-management"

LABELS = [
    ("type:defect", "B22222", "Documented defect from exploratory testing"),
    ("status:open", "1d76db", "Open - reported, awaiting triage"),
    ("status:to-do", "c2e0c6", "To Do - triaged, accepted, queued"),
    ("status:in-progress", "fbca04", "In Progress - being fixed"),
    ("status:fixed", "0e8a16", "Fixed - developer believes resolved"),
    ("status:ready-for-retesting", "0366d6", "Ready for Retesting - awaiting tester verification"),
    ("status:reopened", "d93f0b", "Reopened - retest failed"),
    ("status:closed", "5319e7", "Closed - verified"),
    ("severity:critical", "b60205", "Critical impact"),
    ("severity:high", "d93f0b", "High impact"),
    ("severity:medium", "fbca04", "Medium impact"),
    ("severity:low", "c5def5", "Low impact"),
    ("priority:urgent", "b60205", "Urgent priority"),
    ("priority:high", "d93f0b", "High priority"),
    ("priority:medium", "fbca04", "Medium priority"),
    ("priority:low", "c5def5", "Low priority"),
    ("app:mouthful-foods-website", "1d76db", "Mouthful Foods website"),
]


def run(args):
    return subprocess.run(args, capture_output=True, text=True, cwd=ROOT)


def main():
    for name, color, desc in LABELS:
        # Retry: label creation can fail transiently (e.g. TLS timeout
        # to api.github.com) which would else break issue creation.
        for attempt in range(1, 4):
            r = run(["gh", "label", "create", name, "--color", color,
                     "--description", desc, "--force"])
            if r.returncode == 0:
                print(f"label {name}: ok")
                break
            print(f"label {name}: attempt {attempt} failed: "
                  f"{r.stderr.strip()[:120]}")
            time.sleep(2)
        else:
            print(f"label {name}: FAILED after 3 attempts",
                  file=sys.stderr)
            sys.exit(1)

    with REGISTER.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
        fields = list(rows[0].keys()) if rows else []

    for d in rows:
        if d.get("github_issue"):
            print(f"{d['defect_id']}: already filed as #{d['github_issue']}, skipping")
            continue
        title = f"[{d['defect_id']}] {d['title']}"
        labels_csv = ",".join([
            "type:defect",
            f"status:{d['status'].lower().replace(' ', '-')}",
            f"severity:{d['severity'].lower()}",
            f"priority:{d['priority'].lower()}",
            "app:mouthful-foods-website",
        ])
        ev_links = "\n".join(
            f"- https://github.com/{REPO}/blob/main/{p.strip()}"
            for p in d["evidence_files"].split(";") if p.strip())
        body = f"""## Defect {d['defect_id']} — {d['application']} / {d['module']}

**URL/build:** {d['url_or_build']}
**Environment:** {d['environment']}
**Severity:** {d['severity']} · **Priority:** {d['priority']} · **Status:** {d['status']}

### Steps to reproduce
{d['steps_to_reproduce']}

### Expected result
{d['expected']}

### Actual result
{d['actual']}

### Evidence (in repo)
{ev_links}

_Source of truth: `registers/defects.csv` in this repository. Dashboard: `dashboard/dashboard.html`._
"""
        r = run(["gh", "issue", "create", "--title", title,
                 "--body", body, "--label", labels_csv])
        url = (r.stdout or "").strip()
        if r.returncode != 0:
            print(f"{d['defect_id']}: FAILED\n{r.stderr.strip()}", file=sys.stderr)
            sys.exit(1)
        d["github_issue"] = url.rstrip("/").split("/")[-1]
        print(f"{d['defect_id']} -> {url}")

    with REGISTER.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print("Register updated with GitHub issue numbers.")


if __name__ == "__main__":
    main()
