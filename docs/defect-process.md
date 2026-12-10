# Defect Management Process

## 1. Workflow (required statuses)

```
        ┌──────────────────────────────────────────────┐
        │                                              │
        ▼                                              │
Open → To Do → In Progress → Fixed → Ready for Retesting → Closed
                          ▲                    │
                          └────── Reopened ◀───┘
                               (retest fails)
```

| Status | Meaning | Exit criteria |
|---|---|---|
| Open | Defect reported, not yet triaged | Triage assigns severity/priority/assignee |
| To Do | Triaged, accepted, waiting to be worked on | Developer picks it up |
| In Progress | Being fixed | Fix built |
| Fixed | Developer believes it is resolved | Moved to Ready for Retesting with build/version info |
| Ready for Retesting | Awaiting verification by tester | Retest performed (same steps + regression neighbours) |
| Reopened | Retest failed or regression found | Back to In Progress with retest evidence attached |
| Closed | Retest passed (or accepted as duplicate/won't-fix with rationale) | Terminal |

GitHub Issues mapping: issue state Open/Closed + labels
`status:open`, `status:todo`, `status:in-progress`, `status:fixed`,
`status:ready-for-retesting`, `status:reopened`, `status:closed`
(or a GitHub Project board with those columns). Jira would use the
same states 1:1.

## 2. Severity (impact on the user/product)

| Severity | Definition | Examples |
|---|---|---|
| Critical | App/data unusable, security risk, payment/data loss | Crash on launch, checkout charges twice, auth bypass |
| High | Core flow broken, workaround difficult | Cannot submit registration form, order total wrong |
| Medium | Feature impaired, workaround exists | Broken nav link, validation message missing |
| Low | Cosmetic / minor inconvenience | Typo, alignment, slow-but-working page |

## 3. Priority (business urgency — set at triage, may differ from severity)

| Priority | Meaning |
|---|---|
| Urgent | Fix immediately (release-blocking / many users affected) |
| High | Fix in current sprint |
| Medium | Schedule normally |
| Low | Fix when convenient |

## 4. Bug report template (every defect)

1. **Title:** `<App>: <short symptom>` e.g. "Mouthful Website: signup buttons hidden until modal opened"
2. **Environment:** app/site + version/URL, browser/device, viewport, account type
3. **Steps to reproduce** (numbered, exact)
4. **Expected result**
5. **Actual result**
6. **Evidence:** screenshot(s) / screen recording file names in `evidence/`
7. **Severity / Priority** with one-line justification
8. **Module/application** (for per-module metrics)

## 5. Retesting & regression

- Retest = rerun the original steps on the fixed build + record
  before/after evidence in `evidence/retesting/`.
- Regression = the neighbouring test cases from
  `registers/test-cases.csv` tagged to the same module.
- Pass → Closed. Fail → Reopened with the new evidence; the reopen
  count feeds the dashboard.

## 6. Metrics (dashboard definitions)

| Metric | Definition |
|---|---|
| Total defects | Rows in `registers/defects.csv` (excluding Not-yet-testable scope rows) |
| By severity | Count per Critical / High / Medium / Low |
| Open vs closed | Closed = status Closed; everything else counts as open |
| Resolution rate | Fixed-or-better (Fixed + Ready for Retesting + Closed) ÷ total |
| Reopened | Defects whose status history includes Reopened (tracked in `reopened_count`) |
| Per application/module | Count grouped by `application` / `module` columns |
| Average age of open defects | (Today − reported date) averaged over non-closed defects (reported in the summary) |

## 7. Registers — column definitions

`registers/defects.csv`:
`defect_id, title, application, module, url_or_build, environment,
steps_to_reproduce, expected, actual, severity, priority, status,
assignee, evidence_files, reported_date, reopened_count, github_issue`

`registers/test-cases.csv`:
`test_id, application, module, title, steps, expected_result,
type (exploratory/regression/retest), related_defect_id, status, last_run_date`
