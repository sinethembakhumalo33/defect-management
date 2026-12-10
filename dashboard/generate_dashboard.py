#!/usr/bin/env python3
"""Generate the defect metrics dashboard + summary report.

Reads registers/defects.csv and registers/test-cases.csv (stdlib only,
no dependencies) and writes:
  - dashboard/dashboard.html          (self-contained metrics dashboard)
  - reports/defect-summary.md         (markdown defect summary report)

Metrics (per docs/defect-process.md): total defects, severity split,
open vs closed, resolution rate (Fixed+Ready for Retesting+Closed),
reopened defects, per-application and per-module breakdowns, average
age of open defects (as-of = latest reported_date, for reproducibility).
"""
import csv
import html
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFECTS_CSV = ROOT / "registers" / "defects.csv"
TEST_CASES_CSV = ROOT / "registers" / "test-cases.csv"
DASHBOARD_HTML = ROOT / "dashboard" / "dashboard.html"
SUMMARY_MD = ROOT / "reports" / "defect-summary.md"

SEVERITY_ORDER = ["Critical", "High", "Medium", "Low"]
STATUS_ORDER = ["Open", "To Do", "In Progress", "Fixed",
                "Ready for Retesting", "Reopened", "Closed"]


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def compute_metrics(defects, test_cases):
    total = len(defects)
    by_severity = Counter(d["severity"] for d in defects)
    by_status = Counter(d["status"] for d in defects)
    closed = by_status.get("Closed", 0)
    resolved_or_better = sum(by_status.get(s, 0) for s in
                             ("Fixed", "Ready for Retesting", "Closed"))
    reopened_defects = sum(1 for d in defects if int(d.get("reopened_count") or 0) > 0)

    dates = [date.fromisoformat(d["reported_date"]) for d in defects if d.get("reported_date")]
    as_of = max(dates) if dates else date.today()
    open_ages = [(as_of - date.fromisoformat(d["reported_date"])).days
                 for d in defects
                 if d["status"] != "Closed" and d.get("reported_date")]

    return {
        "total": total,
        "by_severity": by_severity,
        "by_status": by_status,
        "closed": closed,
        "open": total - closed,
        "resolution_rate": (resolved_or_better / total * 100) if total else 0.0,
        "reopened_defects": reopened_defects,
        "by_application": Counter(d["application"] for d in defects),
        "by_module": Counter(d["module"] for d in defects),
        "as_of": as_of,
        "avg_open_age_days": (sum(open_ages) / len(open_ages)) if open_ages else 0.0,
        "tc_total": len(test_cases),
        "tc_by_status": Counter(tc["status"] for tc in test_cases),
    }


def bar_row(label, value, max_value):
    pct = (value / max_value * 100) if max_value else 0.0
    return (f'<tr><td>{html.escape(str(label))}</td>'
            f'<td class="barcell"><div class="bar" style="width:{pct:.1f}%"></div></td>'
            f'<td>{value}</td></tr>')


def severity_table(m):
    rows = "\n".join(bar_row(s, m["by_severity"].get(s, 0), m["total"])
                     for s in SEVERITY_ORDER)
    return f"<table><tr><th>Severity</th><th></th><th>Count</th></tr>{rows}</table>"


def counter_table(title, counter):
    if not counter:
        return f"<h3>{html.escape(title)}</h3><p>None recorded.</p>"
    rows = "\n".join(bar_row(k, v, max(counter.values()))
                     for k, v in counter.most_common())
    return (f"<h3>{html.escape(title)}</h3>"
            f"<table><tr><th>{html.escape(title)}</th><th></th><th>Count</th></tr>{rows}</table>")


def build_html(defects, m):
    status_rows = "\n".join(bar_row(s, m["by_status"].get(s, 0), m["total"])
                            for s in STATUS_ORDER)
    def issue_cell(d):
        num = (d.get("github_issue") or "").strip()
        if num:
            return (f'<td><a href="https://github.com/sinethembakhumalo33/'
                    f'defect-management/issues/{html.escape(num)}">#{html.escape(num)}</a></td>')
        return "<td>—</td>"

    defect_rows = "\n".join(
        "<tr>" + "".join(
            f"<td>{html.escape(d[col])}</td>"
            for col in ("defect_id", "title", "module", "severity", "priority", "status")
        ) + issue_cell(d) + "</tr>" for d in defects)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>EDHost Defect Dashboard</title>
<style>
 body{{font-family:system-ui,Arial,sans-serif;margin:2rem;color:#222}}
 h1{{font-size:1.5rem}} h2{{font-size:1.15rem;margin-top:2rem}}
 .cards{{display:flex;gap:1rem;flex-wrap:wrap}}
 .card{{border:1px solid #ccc;border-radius:8px;padding:1rem;min-width:150px}}
 .card .n{{font-size:1.8rem;font-weight:700}} .card .l{{color:#555}}
 table{{border-collapse:collapse;margin:.5rem 0 1rem}}
 th,td{{border:1px solid #ddd;padding:.35rem .6rem;text-align:left}}
 th{{background:#f4f4f4}} .barcell{{width:280px}}
 .bar{{background:#3b82f6;height:14px;min-width:2px}}
</style></head><body>
<h1>EDHost Defect Dashboard</h1>
<p>As of {m["as_of"].isoformat()} · Source: registers/defects.csv + registers/test-cases.csv</p>
<div class="cards">
 <div class="card"><div class="n">{m["total"]}</div><div class="l">Total defects</div></div>
 <div class="card"><div class="n">{m["open"]}</div><div class="l">Open</div></div>
 <div class="card"><div class="n">{m["closed"]}</div><div class="l">Closed</div></div>
 <div class="card"><div class="n">{m["resolution_rate"]:.1f}%</div><div class="l">Resolution rate</div></div>
 <div class="card"><div class="n">{m["by_severity"].get("Critical",0)}/{m["by_severity"].get("High",0)}</div><div class="l">Critical / High</div></div>
 <div class="card"><div class="n">{m["reopened_defects"]}</div><div class="l">Reopened defects</div></div>
</div>
<h2>By severity</h2>{severity_table(m)}
<h2>By status</h2><table><tr><th>Status</th><th></th><th>Count</th></tr>{status_rows}</table>
{counter_table("By application", m["by_application"])}
{counter_table("By module", m["by_module"])}
<h2>Test cases</h2>
<p>Total test cases: <strong>{m["tc_total"]}</strong> · Average age of open defects:
<strong>{m["avg_open_age_days"]:.1f} days</strong></p>
<table><tr><th>Test-case status</th><th>Count</th></tr>
{"".join(f"<tr><td>{html.escape(k)}</td><td>{v}</td></tr>" for k,v in sorted(m["tc_by_status"].items()))}
</table>
<h2>Defect register</h2>
<table><tr><th>ID</th><th>Title</th><th>Module</th><th>Severity</th><th>Priority</th><th>Status</th><th>GitHub Issue</th></tr>
{defect_rows}</table>
</body></html>"""


def build_md(defects, test_cases, m):
    lines = [
        "# Defect Summary Report",
        "",
        f"Generated from `registers/defects.csv` as of {m['as_of'].isoformat()} "
        "by `dashboard/generate_dashboard.py`.",
        "",
        "## Headline metrics",
        "",
        f"- **Total defects:** {m['total']}",
        f"- **Open:** {m['open']} · **Closed:** {m['closed']}",
        f"- **Resolution rate:** {m['resolution_rate']:.1f}% "
        "(Fixed + Ready for Retesting + Closed ÷ total)",
        f"- **Reopened defects:** {m['reopened_defects']}",
        f"- **Average age of open defects:** {m['avg_open_age_days']:.1f} days",
        "",
        "## By severity",
        "",
        "| Severity | Count |",
        "|---|---|",
    ]
    lines += [f"| {s} | {m['by_severity'].get(s, 0)} |" for s in SEVERITY_ORDER]
    lines += ["", "## By status", "", "| Status | Count |", "|---|---|"]
    lines += [f"| {s} | {m['by_status'].get(s, 0)} |" for s in STATUS_ORDER]
    lines += ["", "## By application", "", "| Application | Count |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in m["by_application"].most_common()]
    lines += ["", "## By module", "", "| Module | Count |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in m["by_module"].most_common()]
    lines += [
        "",
        "## Defects",
        "",
        "| ID | Title | Module | Severity | Priority | Status | GitHub Issue |",
        "|---|---|---|---|---|---|---|",
    ]

    def md_issue(d):
        num = (d.get("github_issue") or "").strip()
        if num:
            return (f"[#{num}](https://github.com/sinethembakhumalo33/"
                    f"defect-management/issues/{num})")
        return "—"

    lines += [
        f"| {d['defect_id']} | {d['title']} | {d['module']} | {d['severity']} "
        f"| {d['priority']} | {d['status']} | {md_issue(d)} |" for d in defects
    ]
    lines += [
        "",
        "## Test cases",
        "",
        f"- **Total:** {m['tc_total']}",
    ]
    lines += [f"- **{k}:** {v}" for k, v in sorted(m["tc_by_status"].items())]
    lines += [
        "",
        "## Scope note",
        "",
        "Exploratory testing to date covers the Mouthful Foods website "
        "(the only target with a confirmed URL/access). Other EDHost "
        "applications/websites are recorded as Blocked in the test case "
        "register until access is confirmed; no defects have been "
        "recorded for them. The 20-defect minimum is therefore not yet "
        "reached — it depends on access being granted.",
        "",
    ]
    return "\n".join(lines)


def main():
    defects = read_rows(DEFECTS_CSV)
    test_cases = read_rows(TEST_CASES_CSV)
    m = compute_metrics(defects, test_cases)
    DASHBOARD_HTML.write_text(build_html(defects, m), encoding="utf-8")
    SUMMARY_MD.write_text(build_md(defects, test_cases, m), encoding="utf-8")
    print(f"Defects: {m['total']} (open {m['open']} / closed {m['closed']}), "
          f"resolution rate {m['resolution_rate']:.1f}%, "
          f"reopened {m['reopened_defects']}")
    print("Severity:", dict(m["by_severity"]))
    print(f"Wrote {DASHBOARD_HTML}")
    print(f"Wrote {SUMMARY_MD}")


if __name__ == "__main__":
    main()
