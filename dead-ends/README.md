# Beyond Speed — abandoned approaches and corrections

Compiled 16 December 2026 from the earlier curated AI record and visible project evidence. These are documented analytical or implementation routes that were ruled out or corrected; they do not establish that the student personally rejected a particular AI suggestion.

| Approach considered or attempted | Evidence / reason | Resulting decision |
|---|---|---|
| Treat overall explanation-only percentage as the timely-subset percentage | Earlier AI record identifies distinct denominators and a rounding correction: 179,797 / 202,645 = 88.73%; timely subset 177,172 / 199,149 = 88.96%. | Use direct overlap from raw rows; preserve both metrics distinctly. See analysis/outcome_analysis.json and 59ec77a. |
| Isolate frozen-account complaints using Sub-issue | dataset_verification.json records 202,645 missing Sub-issue values. Wallet access is not equivalent to frozen accounts. | Mark precise frozen-account comparison untestable. |
| Retain the predicted fraud comparison as a supported finding | 43,525 / 49,044 versus 133,647 / 150,105 timely cases (88.75% vs 89.04%). | Preserve the hunch; report the comparative result as unsupported. See hunch.md and claim register. |
| Treat dashboard suppression as repository-wide protection | Public outcome JSON/CSV contain unsuppressed counts; README commit 26a0b07 records the limitation. | Qualify the protection; public-file improvements remain pending. |
| Treat repository path as isolated browser storage | Deployed DevTools showed a separate project key at the same origin. | Document origin-scoped storage; delete only Beyond Speed reference. Stronger isolation pending. |

Before submission, add genuine session or error evidence for any additional abandoned approach and confirm which decisions were personally made. Do not invent failed trials or rejected prompts.
