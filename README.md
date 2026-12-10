# Defect Management & Test Management — EDHost

Professional defect-management process for EDHost applications:
exploratory testing, a defect register with severity/priority,
reproducible bug reports with evidence, retesting/regression, and a
metrics dashboard — tracked in **GitHub Issues** (Jira-compatible
workflow; see `docs/defect-process.md`).

## Scope

### Applications (as provided)

| # | Application | Access status |
|---|-------------|---------------|
| 1 | Mouthful Foods Consumer | To confirm (mobile app) |
| 2 | Mouthful Foods Driver | To confirm (mobile app) |
| 3 | Paletees | To confirm |
| 4 | Palettes Professionals | To confirm |
| 5 | Sports Africa | To confirm |
| 6 | Ask a Friend to Pay | To confirm (mobile app) |
| 7 | ChitChat Messenger | To confirm (mobile app) |
| 8 | ChitChat Business | To confirm |
| 9 | Lefase | To confirm |

### Websites

| # | Website | URL / access |
|---|---------|--------------|
| 1 | Mouthful Foods website | https://mouthfulfoods.com/ — **verified reachable (HTTP 200)** |
| 2 | ChitChat website (listed twice by the requester — counted once) | To confirm URL |
| 3 | Palettes website | To confirm URL |
| 4 | Ask a Friend to Pay website | To confirm URL |

> **Honesty rule for this project:** defects are only recorded with
> evidence from actual exploratory testing. Applications/websites
> without access or a URL are logged as *Not yet testable*, never
> given invented defects. The brief's "minimum 20 defects
> **where available**" is applied on that basis.

## Deliverables plan

| Deliverable | Artefact | Status |
|---|---|---|
| Jira project or GitHub Issues board | GitHub Issues + status labels / Project board in a dedicated repo | Planned |
| Minimum 20 documented defects (where available) | `registers/defects.csv` + GitHub Issues | Planned — from exploratory testing |
| Test case register | `registers/test-cases.csv` | Planned |
| Defect tracking dashboard | `dashboard/` — generated HTML (`dashboard/generate_dashboard.py` reads the registers) | Planned |
| Defect summary report | `reports/defect-summary.md` (generated from the register) | Planned |
| Retesting evidence | `evidence/retesting/` (before/after screenshots, dates, tester) | Planned |

Dashboard metrics (brief's additional challenge): total defects;
Critical/High/Medium/Low counts; open vs closed; resolution rate;
reopened count; defects per application/module.

## Required defect workflow

`Open → To Do → In Progress → Fixed → Ready for Retesting → Closed`,
with `Reopened` looping back from retest failure. Full definitions,
severity/priority criteria and closure rules:
[`docs/defect-process.md`](docs/defect-process.md).

## Project structure

```
defect-management/
├── docs/
│   └── defect-process.md      # taxonomy, workflow, metrics definitions
├── registers/
│   ├── defects.csv            # defect register (dashboard data source)
│   └── test-cases.csv         # test case register
├── dashboard/                 # generate_dashboard.py + generated HTML
├── reports/                   # defect summary report (generated)
└── evidence/                  # screenshots / recordings per defect
    └── retesting/             # before/after retest evidence
```

## Status

- [x] Turn 1: `README.md`, `docs/defect-process.md`
- [ ] Next: registers (`defects.csv`, `test-cases.csv`) seeded from exploratory testing of the Mouthful website
