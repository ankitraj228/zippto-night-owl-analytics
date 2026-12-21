# Zippto Night Owl · final submission sheet

**Project status** — Completed and verified on 21 December 2026. Owner review pending. No assessment submission has been made.

**Deadline** — Sunday, 27 December 2026 at 11:59 PM IST. The assessment locks submitted links. Review each link before submitting.

## Links to review and copy

| Field | Public URL | Signed-out Chrome verification |
| --- | --- | --- |
| Repository | https://github.com/ankitraj228/zippto-night-owl-analytics | Public repository page opened with HTTP 200 |
| Live dashboard | https://zippto-night-owl-analytics.streamlit.app/ | Overview loaded without login. Night filter updated the KPI cards |
| Report | https://github.com/ankitraj228/zippto-night-owl-analytics/blob/main/reports/Zippto_Night_Owl_Executive_Report.pdf | GitHub rendered the first page. The 12-page PDF download matched the reviewed file |
| CFO memo | https://github.com/ankitraj228/zippto-night-owl-analytics/blob/main/reports/CFO_Memo.pdf | GitHub rendered the memo. Download matched the reviewed one-page PDF |

**Repository creation** — GitHub reports 2026-12-21T08:18:54Z, equivalent to 21 December 2026 at 13:48:54 IST. Visibility is PUBLIC. Creation was after the 00:00 IST cutoff.

## What you built, in 3 lines

Copy only the following three lines.

```text
This project evaluates whether Zippto's midnight-to-4 AM deliveries are profitable across four cities.
It uses SQL, DuckDB and Python to clean orders, model costs and analyze a randomized fee waiver in a Streamlit dashboard.
Night orders lost ₹21.52 each. The waiver lifted orders per user by 14.85% but cut variable contribution by ₹12.48 per user. End the blanket waiver and pilot paid service in Bengaluru.
```

**Character count** — 409 including spaces and two LF line breaks, excluding any trailing newline. Limit 600.

## Verification notes

- All 12 business answers have [executable SQL and results](reports/answer_table.md). An independent pandas reconstruction from the original files agreed with the SQL. No official answer key was available.
- M1–M7 are covered by the [audit](reports/data_quality_report.md), [economics](reports/city_costs.csv), answer table, [experiment](reports/experiment.md), dashboard, memo and [AI judgment log](reports/ai_judgment.md).
- The signed-out dashboard showed 173,726 deliveries overall and 29,343 at night. Night contribution was −₹631,513, or −₹21.52 per order. Automated tests include a combined city, week, hour, time band and assignment selection, empty results and query checks.
- Local checks passed all 39 tests. The tracked files and history were checked for common credential patterns and customer IDs. Raw files and individual records remain excluded.
- AI assisted implementation, documentation and testing. Review the [35 interview questions](docs/interview_preparation.md) and explain the assumptions in your own words. A paid pilot is a recommendation, not an observed rollout.
