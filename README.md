
# Beyond Speed

## The Role of Leadership and Organisational Culture in Customer Complaint Handling at a Digital Payments Firm

**Decision-making role:** Head of Customer Operations  
**Organisational context:** A typical, unnamed US digital payments firm  
**Project type:** Academic research and interactive decision-support prototype  
**December 2026**

## Live prototype

- [Beyond Speed — Customer landing page](https://dhruvwaghela710-cell.github.io/beyond-speed/)
- [Executive Decision Centre](https://dhruvwaghela710-cell.github.io/beyond-speed/app.html)

## 1. Project purpose

Beyond Speed investigates whether a strong timely-response performance measure can conceal differences in recorded complaint outcomes.

The project explores how leadership priorities, organisational culture, performance measurement and access to human escalation could influence complaint-handling practices.

The central principle is that a timely response is not necessarily a meaningful resolution.

## 2. Dataset and methodology

Source: Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database.

- Original dataset: 19,852,861 complaint records
- Original variables: 15
- Selected records: 202,645
- Duplicate selected complaint IDs: 0
- Analysis period: 2017–2026
- Main dataset downloaded: 14 December 2026
- Reporting year 2026 is incomplete

Exact product filter:

Money transfer, virtual currency, or money service.

The analysis uses Python and pandas, with an independent verification method implemented using the Python standard CSV library.

All five independent count comparisons matched.

The dataset represents complaints across firms within the selected product category, not the internal performance of one individual company.

## 3. Key findings

| Metric | Numerator | Denominator | Result |
|---|---:|---:|---:|
| Timely response | 199,149 | 202,645 | 98.27% |
| Explanation-only closure among timely complaints | 177,172 | 199,149 | 88.96% |
| Recorded relief among timely complaints | 20,196 | 199,149 | 10.14% |

The remaining 1,781 timely complaints fall into other recorded outcome categories.

These findings demonstrate that timeliness alone does not describe the distribution of recorded complaint outcomes.

Explanation-only closure does not necessarily indicate inadequate service. Recorded relief is not a direct measure of customer satisfaction or resolution quality.

## 4. Original hunch versus evidence

The initial hunch suggested that fraud and frozen-account complaints might be more likely to receive explanation-only responses.

The comparative findings were:

- Fraud or scam: 88.75% (43,525 of 49,044 timely complaints).
- All other issues: 89.04% (133,647 of 150,105 timely complaints).

The comparative fraud interpretation was not supported.

Frozen-account complaints could not be isolated precisely because the selected Sub-issue field was empty.

Management pressure, organisational culture and metric gaming remain possible explanations rather than empirically established causes.

The original hunch and pre-analysis metric definitions are preserved in the repository.

## 5. Leadership decision

Two options are presented:

### Option A — Retain timeliness alone

Continue monitoring response deadlines without introducing additional outcome-quality measures.

### Option B — Pilot a balanced scorecard (proposed)

Retain timely-response monitoring while introducing:

- Independently audited case quality.
- Monitoring of recorded complaint outcomes.
- Accessible human escalation.
- Customer feedback.
- Clearer accountability and case ownership.

Recorded relief should not become a mandatory performance quota.

The proposed change should be reconsidered if a pilot fails to improve independently audited resolution quality or customer access, or materially worsens timeliness without offsetting benefit.

The board retains final decision authority.

## 6. Historical customer experiences

A separate July 2026 CFPB historical narratives archive was used to provide illustrative customer experiences.

- Archive records: 672,036
- Selected product-category records: 3,474
- Records containing nonblank narratives: 781
- Timely explanation-only records with narratives: 652

Three purposively selected accounts illustrate:

1. Repeated rejection of a fraud claim.
2. A request for human review following account restriction.
3. Money remaining in pending transactions.

These accounts are paraphrased consumer allegations, not independently established facts.

They are illustrative rather than representative. No random sampling or systematic thematic coding was conducted.

The historical archive does not replace or alter the main quantitative analysis.

## 7. Interactive prototype

The website includes:

- Executive headline indicators.
- Interactive complaint-issue filtering.
- Recorded outcome visualisations.
- Annual complaint volume.
- Issue-level comparisons.
- Board decision alternatives.
- Historical customer experiences.
- Simulated human-review pathway.
- Evidence Centre.
- Light and dark display modes.
- Responsive mobile layout.

The customer-facing pathway is a simulation. No actual complaint is submitted and no human reviewer is notified.

## 8. Testing and verification

Testing conducted on the locally hosted prototype and the deployed GitHub Pages website.

### Analytical verification

- Five out of five independent count comparisons matched.
- No duplicate complaint IDs within the selected records.
- Dashboard headline figures reconciled with stored analytical results.

### Customer Voice testing

Six selected functional checks passed on the deployed website:

- Empty-form validation.
- Simulated human-review submission.
- Reference and timestamp generation.
- Browser storage data minimisation.
- Local reference deletion.
- Network activity inspection during submission.

Chrome Developer Tools showed that the tested Beyond Speed local storage object contained only a reference ID and timestamp.

No network requests were observed during the monitored simulated submission.

### Mobile testing

Nine selected mobile visual and interaction checks passed at an emulated 400 × 693 pixel viewport, including the dashboard overview, issue comparison, historical experiences, Customer Voice and Evidence Centre table scrolling.

These checks do not establish universal device compatibility, comprehensive accessibility compliance or production-level security.

## 9. Ethics, privacy and limitations

The prototype uses aggregate analytical outputs and paraphrased historical consumer accounts.

Raw individual complaint records and raw historical narratives are intended to remain outside the public repository.

Company names, complaint IDs and exact monetary amounts are omitted from the public historical experience summaries.

The simulated human-review form is intended for fictional information only.

### Improved privacy and disclosure controls

On 16 December 2026, public disclosure controls were improved through GitHub commit `2fba161`.

- The minimum nonzero issue-level count threshold was increased from three to ten.
- Five affected complaint categories were combined into a single privacy group, reducing the published categories from 17 to 13.
- Consistent grouping was implemented across the dashboard, public JSON and CSV analytical outputs.
- Zero counts remain permitted.
- All 202,645 selected complaint records were retained.
- Original headline statistics and numerical reconciliation were preserved.

### Post-update verification

The following checks were completed on the deployed website:

- Successful loading of the updated dashboard.
- Preservation of all four headline statistics.
- Combined privacy group available in the interactive dropdown.
- Correct chart updates and grouped outcome calculations.
- Public JSON disclosure-control policy verified.
- Public CSV grouping and visible count threshold verified.

The combined category contains 4,753 complaints, including 4,605 timely complaints. Of these, 3,924 received explanation-only outcomes, 652 received recorded relief and 29 received other outcomes.

### Browser storage privacy improvement

On 16 December 2026, commit `8b327e1` replaced persistent browser storage of simulated customer references with temporary page-only acknowledgements.

- Simulated references and timestamps are displayed temporarily.
- Complaint messages are cleared after submission.
- References disappear when the page is reloaded.
- Users can manually delete temporary references.
- The prototype attempts to remove its legacy local storage key without clearing unrelated storage entries.
- Customer-facing privacy notices explain the simulated nature of the service.

### Browser storage verification

The following eleven selected checks passed in the tested Chrome environment:

- Updated privacy notice displayed.
- Simulated complaint submission.
- Temporary reference generation.
- Timestamp generation.
- Complaint text clearance.
- Manual reference deletion.
- Reference disappearance after reload.
- Local storage inspection.
- Session storage inspection.
- Controlled legacy-key removal with an unrelated storage entry retained.
- Preservation of all four headline dashboard statistics.

### Additional responsive testing

Ten selected checks were completed on 16 December 2026 using a Chrome-emulated mobile viewport of 360 x 800 pixels:

- Responsive navigation layout.
- Four headline statistics.
- Fraud complaint chart display.
- Dropdown interaction and combined privacy grouping.
- Issue comparison display.
- Board decision section.
- Historical customer experiences overview.
- Customer Voice submission and temporary reference generation.
- Evidence Centre horizontal table scrolling.
- Light and dark mode display.

All ten selected checks produced the expected observed results. These checks supplement the earlier testing at 400 x 693 pixels.

### Remaining privacy and technical limitations

- Original unsuppressed aggregate counts remain accessible through historical GitHub commits.
- Previously published aggregates and external sources may permit reconstruction.
- Category grouping reduces current disclosure exposure but does not guarantee anonymity.
- Temporary references reduce persistent storage exposure but do not guarantee isolation from other same-origin scripts.
- Legacy-key cleanup was verified in the tested browser only.
- Responsive testing used emulated mobile viewports rather than physical devices.
- Issue comparison sorting and switching back from light to dark mode were not independently verified at the additional viewport.
- Selected visual and functional checks do not establish comprehensive accessibility compliance, universal device compatibility or production-level security.

A production implementation would require stronger security isolation, further disclosure-risk assessment, consent mechanisms, restricted reviewer access, appropriate security testing and a documented retention policy.


### Research limitations

- Recorded complaint outcomes are indirect indicators, not direct measures of resolution quality.
- Published complaint counts are not population-adjusted complaint rates.
- Complaint records are not necessarily unique individuals.
- No individual company filter was applied.
- The selected product category is broader than digital payments alone.
- Historical alternative product labels were excluded.
- The 2026 reporting year is incomplete.
- Organisational culture and management pressure cannot be established causally from these data.

## 10. Evidence and reproducibility

| Evidence | Repository file |
|---|---|
| Original research hunch | [hunch.md](hunch.md) |
| Pre-analysis definitions | [metric-definition.md](metric-definition.md) |
| Dataset verification | [dataset_verification.json](analysis/dataset_verification.json) |
| Dataset verification code | [verify_dataset.py](analysis/verify_dataset.py) |
| Outcome analysis | [outcome_analysis.json](analysis/outcome_analysis.json) |
| Analysis code | [analyse_outcomes.py](analysis/analyse_outcomes.py) |
| Issue-level results | [issue_outcomes.csv](analysis/issue_outcomes.csv) |
| Independent verification | [independent_check.json](analysis/independent_check.json) |
| Independent verification code | [independent_check.py](analysis/independent_check.py) |
| Insight register | [insight-register.md](analysis/insight-register.md) |
| Claim verification register | [claim-register.md](analysis/claim-register.md) |
| Data dictionary | [data-dictionary.md](analysis/data-dictionary.md) |
| Historical narrative methodology | [historical-narratives-method.md](historical-narratives-method.md) |

Original analytical commit: `59ec77a`

Initial website deployment commit: `6fa0e67`

See the data dictionary for reproducibility requirements and dataset preparation.

## 11. Official data sources

- [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)
- [CFPB Historical Consumer Complaint Narratives Archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/)

## 12. AI assistance and human accountability

Generative AI assisted with project development, analytical guidance, prototype implementation, documentation and testing support.

Numerical claims were checked against stored analytical outputs and independently calculated counts. Prototype behaviour was inspected through browser-based testing.

AI-generated interpretations remain subject to human review. The proposed leadership decision remains a human governance responsibility.

## Conclusion

Beyond Speed proposes moving beyond a single speed-based performance indicator towards a more balanced approach to complaint handling, combining timeliness, independently assessed case quality, customer voice and accountable leadership.

This is an academic decision-support prototype, not a live financial service or complaint-handling platform.



## 17 December 2026 — Operational pilot upgrade

The proposed board decision is a 90-day balanced complaint-handling pilot, not an observed intervention. The original CFPB dataset, pre-analysis definition and hunch remain unchanged. The comparative fraud hunch is not supported (88.75% versus 89.04% for other timely issues); frozen accounts cannot be isolated precisely. The data do not establish management pressure or customer satisfaction.

- Days 1–30: Customer Operations and Quality Assurance establish internal baselines and an audit rubric; agree numerical guardrails before the trial.
- Days 31–60: team leaders protect review time; independent reviewers assess complex or repeated disputes; staff can flag premature closure without penalty.
- Days 61–90: Quality Assurance evaluates audited quality, customer access, case mix and workload; Finance estimates actual costs.
- Day 90: the board decides whether to continue, revise or stop. Continue only if quality and access improve within agreed timeliness, workload and cost guardrails. No relief quotas. Before-and-after evidence alone does not establish causation.

The proposed scorecard covers timeliness and outcomes, independent case quality, customer access and follow-up, and staff capacity and voice. Internal baselines, costs and numerical targets are not available in the public dataset. Staff needs are inferred, not interview findings. The Customer Voice route remains a customer simulation, not an employee reporting channel.

### Evidence navigation

| Evidence | Location |
|---|---|
| Live pages | [Landing page](https://dhruvwaghela710-cell.github.io/beyond-speed/) · [Board decision](https://dhruvwaghela710-cell.github.io/beyond-speed/app.html#decision) |
| Original expectation and definition | [Hunch](hunch.md) · [Metric definition](metric-definition.md) |
| Data and reproducibility | [Data dictionary](analysis/data-dictionary.md) · [Dataset verification](analysis/dataset_verification.json) · [Independent check](analysis/independent_check.json) |
| Results and claim tests | [Stored summary](analysis/outcome_analysis.json) · [Issue CSV](analysis/issue_outcomes.csv) · [Insight register](analysis/insight-register.md) · [Claim register](analysis/claim-register.md) |
| Customer evidence | [Historical narrative method](historical-narratives-method.md) |
| AI and abandoned approaches | [AI log](ai-log/README.md) · [Dead ends](dead-ends/) |
| Build history | [Commits](https://github.com/dhruvwaghela710-cell/beyond-speed/commits/main/) · [Deployments](https://github.com/dhruvwaghela710-cell/beyond-speed/actions) |

### Upgrade verification

On 17 December, the student uploaded the revised app.html. GitHub Pages workflow #11 on main showed success (48 seconds). Student screenshots showed the original board options and hunch comparison, the new pilot, scorecard, theory applications, stakeholder trade-offs and reversal conditions on desktop. Selected Chrome emulation screenshots at 360 × 800 showed the new cards stacking vertically and readable text; unrelated storage details are excluded from the cropped appendix evidence. This is not a physical-device, accessibility or security audit. Full post-upgrade regression checks of the headline figures, filters, temporary reference and theme switching are pending at this documentation snapshot. Earlier pre-upgrade tests remain historical evidence.
