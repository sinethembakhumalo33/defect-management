# Defect Summary Report

Generated from `registers/defects.csv` as of 2026-12-10 by `dashboard/generate_dashboard.py`.

## Headline metrics

- **Total defects:** 9
- **Open:** 9 · **Closed:** 0
- **Resolution rate:** 0.0% (Fixed + Ready for Retesting + Closed ÷ total)
- **Reopened defects:** 0
- **Average age of open defects:** 0.0 days

## By severity

| Severity | Count |
|---|---|
| Critical | 0 |
| High | 1 |
| Medium | 2 |
| Low | 6 |

## By status

| Status | Count |
|---|---|
| Open | 9 |
| To Do | 0 |
| In Progress | 0 |
| Fixed | 0 |
| Ready for Retesting | 0 |
| Reopened | 0 |
| Closed | 0 |

## By application

| Application | Count |
|---|---|
| Mouthful Foods Website | 9 |

## By module

| Module | Count |
|---|---|
| Modals | 2 |
| Review Form | 1 |
| Driver Signup | 1 |
| Signup Modal | 1 |
| Global Links | 1 |
| Navigation | 1 |
| Header | 1 |
| Global Headers | 1 |

## Defects

| ID | Title | Module | Severity | Priority | Status | GitHub Issue |
|---|---|---|---|---|---|---|
| DEF-001 | Star rating values submitted with mojibake encoding | Review Form | Medium | Medium | Open | [#1](https://github.com/sinethembakhumalo33/defect-management/issues/1) |
| DEF-002 | Driver agreement button bypasses required-field validation | Driver Signup | High | High | Open | [#2](https://github.com/sinethembakhumalo33/defect-management/issues/2) |
| DEF-003 | Driver signup has two inconsistent entry flows | Signup Modal | Medium | High | Open | [#3](https://github.com/sinethembakhumalo33/defect-management/issues/3) |
| DEF-004 | Links opening new tabs lack rel=noopener protection | Global Links | Low | Medium | Open | [#4](https://github.com/sinethembakhumalo33/defect-management/issues/4) |
| DEF-005 | Navigation anchors do not update the URL hash | Navigation | Low | Low | Open | [#5](https://github.com/sinethembakhumalo33/defect-management/issues/5) |
| DEF-006 | Interactive elements nested invalidly in modal cards | Modals | Low | Medium | Open | [#6](https://github.com/sinethembakhumalo33/defect-management/issues/6) |
| DEF-007 | Signup call-to-action label differs between desktop and mobile | Header | Low | Low | Open | [#7](https://github.com/sinethembakhumalo33/defect-management/issues/7) |
| DEF-008 | HTTP Content-Type header lacks charset | Global Headers | Low | Low | Open | [#8](https://github.com/sinethembakhumalo33/defect-management/issues/8) |
| DEF-009 | App-option cards depend entirely on JavaScript with href=# fallback | Modals | Low | Low | Open | [#9](https://github.com/sinethembakhumalo33/defect-management/issues/9) |

## Test cases

- **Total:** 20
- **Blocked:** 1
- **Blocked - URL to confirm:** 3
- **Blocked - access to confirm:** 3
- **Failed:** 3
- **Passed:** 10

## Scope note

Exploratory testing to date covers the Mouthful Foods website (the only target with a confirmed URL/access). Other EDHost applications/websites are recorded as Blocked in the test case register until access is confirmed; no defects have been recorded for them. The 20-defect minimum is therefore not yet reached — it depends on access being granted.
