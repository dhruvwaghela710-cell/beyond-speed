# Beyond Speed — AI session record

Curated record compiled 16 December 2026. Not a complete transcript. Earlier excerpts are reproduced from the existing 14 December working record, not independently rechecked against a full export.

1. Chronological activity log

01  Topic selection and lecturer email

Summary: The student asked whether to retain or combine the complaint-handling topic and requested an email. AI recommended the unnamed US digital payments firm, Head of Customer Operations seat, CFPB dataset and balanced scorecard question; drafted email. Lecturer approval was subsequently pasted by student.

02  Hunch review

Summary: Student supplied multiple versions. AI compared, recommended changes and explicitly suggested wording substitutions. Student supplied the final version and committed it. Disclose this feedback; do not describe the hunch as entirely AI-free.

03  Repository and pre-analysis definition

Summary: AI provided GitHub setup instructions and drafted metric-definition.md. Student made commits d2952f3 and e55c9cd. Proxy distinguishes explanation-only, monetary and non-monetary relief, other and missing outcomes.

04  Data acquisition and environment

Summary: AI guided official full ZIP download, extraction and Terminal checks. Student supplied screenshots of 378.3 MB ZIP, 6.03 GB CSV, Python 3.14.6 and pandas 3.0.3.

05  Dataset verification

Summary: AI wrote verify_dataset.py using pandas chunks of 100,000 rows, exact product filter and ID/missing-value checks. Student executed script; results: 19,852,861 rows and 202,645 selected, no duplicate selected IDs. Evidence E08/E09.

06  Outcome analysis

Summary: AI wrote analyse_outcomes.py, grouping Issue, Timely response? and Company response to consumer. Student ran it; 177,172 / 199,149 timely cases explanation-only. Evidence E10.

07  Independent computational method

Summary: AI wrote independent_check.py using csv.DictReader; student executed it. Five counts matched pandas; issue rates reproduced. Independent method does not mean independently authored by student. Evidence E11.

08  AI output verification

Summary: AI initially stated 88.72% for overall explanation-only rate. Student ran AI-suggested arithmetic command, obtaining 88.73%. Evidence E14. This is a genuine small error; a more substantive AI check remains desirable.

09  GitHub publication

Summary: AI advised correcting upload path and later insight-register filename before commit. Student implemented corrections. Analysis commit 59ec77a.

10  Documentation

Summary: AI drafted insight register, claim register and data dictionary; student uploaded and committed them (ee64982, 3ca6c75, 783a217). Student should review accuracy and ownership of decisions.

2. Selected verbatim conversation excerpts

Hunch review

Assistant (excerpt): “Make your first sentence a testable suspicion and your second sentence a possible leadership or human-factors explanation.”

Final hunch

User (excerpt): “Hunch (14 December 2026): Even though the digital payments segment's overall timely-response rate looks high on paper, I suspect it hides a big gap in recorded complaint outcomes—specifically that fraud and frozen-account complaints are more likely to be closed with explanation-only responses rather than recorded relief. I think management's heavy focus on hitting timeliness targets may push teams to close cases too quickly without proper human escalation, leaving customers with complex complaints needing additional human intervention.”

Hunch preservation

Assistant (excerpt): “Your hunch is now final. Preserve your exact wording, commit it today and do not edit it afterwards.”

Data processing choice

Assistant (excerpt): “Since the dataset is 6.03 GB, we will use Python's chunk-based processing method.”

Metric limitation

Assistant (excerpt): “The CFPB dataset does not directly measure resolution quality or customer satisfaction.”

Outcome interpretation

Assistant (excerpt): “But we cannot yet say that 88.72% of timely complaints received explanation-only responses. These are separate aggregate counts. We must calculate their overlap directly from the raw records, exactly as Victor recommended.”

Sub-issue limitation

Assistant (excerpt): “The Sub-issue column is completely empty in our filtered dataset.”

Avoid overclaiming

Assistant (excerpt): “We must not describe every wallet-access complaint as a frozen-account complaint.”

Hunch contradiction

Assistant (excerpt): “We should not change our hunch to fit these results. Instead, we should acknowledge that the evidence challenges our initial expectations.”

Independent method

Assistant (excerpt): “We will now verify our main numbers using Python's built-in CSV library instead of pandas.”

AI verification

Assistant (excerpt): “One rounding correction for our records: the overall explanation-only rate is 88.73% when rounded to two decimal places. That is not yet the explanation-only rate among timely complaints.”

AI verification command

Assistant (excerpt): “python3 -c "print('Unrounded:', 179797/202645*100); print('Rounded:', round(179797/202645*100, 2))"”

Upload correction

Assistant (excerpt): “Do not commit the current upload yet. Share a screenshot after dragging the entire folder so we can confirm the structure.”

Post-analysis comparator

Assistant (excerpt): “This comparative interpretation is specified here after the initial analysis and is not presented as a preregistered statistical test.”

3. Traceable AI correction and verification

Original AI displayed figure: 88.72% (overall explanation-only rate). Calculation: 179,797 / 202,645 × 100 = 88.72511041476474%, rounding to 88.73%. The distinct primary metric is 177,172 / 199,149 × 100 = 88.96454413529568%, rounding to 88.96%. Screenshot E14 and dataset_verification.json / outcome_analysis.json support this check. The assistant proposed the check; student executed it.

Another genuine methodological correction: the initial expectation concerning frozen accounts was not directly testable because the Sub-issue field is empty for all selected rows. Wallet fund-access is a broader category; the assistant advised against treating it as equivalent. Fraud explanation-only rate 88.75% vs all other issues 89.04% is a post-analysis comparison, not a preregistered test.

No claim is made that the student independently rejected an AI suggestion, experienced automation bias or wrote a Struggle entry. Those must be documented from genuine personal experience, with actual evidence if required.

4. Source files and outstanding records

GitHub: https://github.com/dhruvwaghela710-cell/beyond-speed ; analysis scripts and outputs committed at 59ec77a. Evidence appendix contains the actual terminal and repository screenshots. Source outputs: dataset_verification.json, outcome_analysis.json, issue_outcomes.csv, independent_check.json.

Keep the full original ChatGPT conversation as a separate source: use the browser print/save function or ChatGPT data export, checking that all messages are included. This selected record does not replace that complete transcript. Additional AI sessions, website development/testing, qualitative research and final decisions must be appended as they occur. Review private information before public publication.

## Additional consequential interactions, 15–16 December (retrospective summaries)

- Prototype: AI guided dashboard, customer landing page, simulated review and source links. Student supplied local and deployed screenshots and committed 6fa0e67. Accepted as a demonstration, not a live service.

- Historical archive: AI assisted selection and documentation of three illustrative accounts. Method file records 672,036 archive rows, 3,474 filtered, 781 narratives and 652 timely explanation-only narratives. Qualified: not representative; exact customer quotation and private locator still need confirmation.

- Browser testing: screenshots show required-field validation, reference generation, local storage ID/time, reference deletion and no observed requests during monitored submission. Qualified: one emulated viewport; no comprehensive security audit.

- Privacy: AI initially described the local trace as customer-only; DevTools revealed another project key at the same origin. README now acknowledges shared-origin access and unsuppressed public aggregate counts (26a0b07). Controls not yet fixed.

- Academic drafting: AI drafted memo, report, decision record and appendix. User must verify sources, personal decisions and reconstructed test expectations. No AI writing for the Struggle or personal audit.

- AI proposed additional suppression and phone testing; user agreed to prioritise written deliverables before technical improvements. This is a deferral, not a completed fix.

## Original session evidence still to attach

Add redacted genuine session screenshots or exported excerpts here, with dates and source labels. This summary does not substitute for original sessions. Do not publish private data or a full unreviewed chat.


## Final AI-use update — 17 December 2026

### AI tool identification
- ChatGPT was the generative AI tool used for this project, as confirmed by the student.

### Privacy remediation — 16 December 2026
- ChatGPT assisted with identifying disclosure risks in the public JSON and CSV files and implementing consistent privacy grouping.
- The student implemented and checked the changes. Five affected categories were combined, reducing 17 categories to 13, with a minimum nonzero published count of 10.
- Evidence: commit 2fba161.

### Browser storage remediation
- ChatGPT assisted with replacing persistent localStorage references with temporary page-only acknowledgements.
- The student implemented the changes and tested reference generation, deletion, page reload and selective legacy-key cleanup using Chrome Developer Tools.
- Evidence: commit 8b327e1.

### Final responsive and privacy testing
- The student performed additional mobile viewport testing at 360 x 800 pixels and documented the observed results and remaining limitations.
- Evidence: commit d105833 and updated evidence appendix.
- These improvements reduce privacy exposure but do not guarantee anonymity or complete security. Earlier public commits remain in repository history.

### Academic integrity and responsibility
- ChatGPT assisted with analysis, coding, troubleshooting and permitted academic drafting. The student executed checks, reviewed results and made repository commits.
- ChatGPT also provided reflection questions and collected the student's original responses as private working notes. The final Struggle, human traces and closing audit must be independently completed by the student without AI writing, editing, translation or polishing.
- A genuinely rejected AI suggestion must be supported by actual evidence and must not be invented.



## 17 December 2026 — Peer reference and operational pilot upgrade

Tool: ChatGPT. The student requested a read-only comparison with a peer project and subsequently asked for improvements to Beyond Speed. The student explicitly questioned changing to synthetic data; the existing real CFPB dataset, original hunch and calculations were retained. No peer code or text was intentionally incorporated into the upgrade, and no edits to the peer repository were requested or made through this workflow.

ChatGPT proposed a 90-day pilot and a four-area scorecard to make the existing recommendation more operational. The student approved proceeding. AI prepared an app.html revision and drafted revisions to the analysis report, board memo and decision record. The student uploaded app.html to main, corrected a local filename conflict, committed the change and supplied the deployment and browser screenshots. The new pilot is a management proposal: internal baselines, staffing, costs and numerical thresholds are not measured by the CFPB dataset. Staff needs are inferred. The board retains decision authority. Theory-to-practice connections in the upgrade are retrospective applications, not proof of the original design chronology.

Verification: GitHub Pages workflow #11 showed success; desktop screenshots showed the added sections and preserved hunch comparison; selected 360 × 800 emulation screenshots showed readable stacked cards. AI assisted cropping five screenshots to remove unrelated browser storage details. No physical-device or comprehensive security/accessibility test is claimed. Post-upgrade functional regression testing remains pending at this snapshot; earlier functional passes preceded the HTML replacement.

AI also drafted this README/log addition. The student must review the wording against actual actions before committing. Personal Struggle entries, human traces and the closing audit must be produced independently in accordance with the assignment restrictions; this AI log is not a substitute for them.
