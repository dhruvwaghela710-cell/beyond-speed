# Beyond Speed — Data Dictionary and Reproducibility

Date: 14 December 2026
Seat: Head of Customer Operations
Analysis commit: 59ec77a

## 1. Dataset provenance

Dataset: CFPB Consumer Complaint Database
Publisher: Consumer Financial Protection Bureau (USA)
Access: Public open data
Download date: 14 December 2026

Official source:
https://www.consumerfinance.gov/data-research/consumer-complaints/

Original archive: complaints.csv.zip
Compressed size: 378.3 MB
Extracted file: complaints.csv
Exact extracted size: 6,027,968,173 bytes

Original rows: 19,852,861
Original columns: 15
Filtered rows: 202,645
Excluded rows: 19,650,216

The selected records cover 2017–2026.
The 2026 reporting year is incomplete.

## 2. Scope and filtering

The project represents a typical, unnamed US
digital payments firm.

Exact product filter:
Money transfer, virtual currency, or money service

No individual company filter was applied.

The selected category includes money transfer,
virtual currency and money services. It is broader
than digital payments alone.

Historical alternative product labels were excluded
to preserve the original committed filter.

No random sampling was performed.

## 3. Data dictionary

| Column | Description | Analytical use |
|---|---|---|
| Date received | Date CFPB received complaint | Annual complaint counts |
| Product | Financial product category | Main dataset filter |
| Sub-product | More specific product category | Available for further analysis |
| Issue | Main complaint issue | Issue-level outcome comparisons |
| Sub-issue | More detailed issue category | Unusable in filtered records |
| Company public response | Company's public response field | Not used in primary metrics |
| Company | Company associated with complaint | No company-level filter |
| State | Consumer's reported state | Not used |
| ZIP code | Consumer postal code | Not used for privacy reasons |
| Tags | Additional complaint classifications | Not used |
| Submitted via | Complaint submission channel | Not used |
| Date sent to company | Date complaint was sent to company | Not a resolution date |
| Company response to consumer | Recorded response category | Resolution-quality proxy |
| Timely response? | Whether response was recorded as timely | Primary timeliness measure |
| Complaint ID | Complaint record identifier | Duplicate-ID verification |

Field descriptions are working analytical definitions.
Complaint IDs identify complaint records, not unique
individual customers.

## 4. Data-quality checks

Filtered records: 202,645
Distinct nonempty complaint IDs: 202,645
Duplicate complaint ID occurrences: 0

| Field checked | Missing values |
|---|---:|
| Complaint ID | 0 |
| Date received | 0 |
| Product | 0 |
| Sub-product | 0 |
| Issue | 0 |
| Sub-issue | 202,645 |
| Company response to consumer | 0 |
| Timely response? | 0 |

All selected Sub-issue values are empty.

Frozen-account complaints cannot therefore be
precisely isolated using this field.

No records were removed through imputation
or duplicate-ID cleaning.

## 5. Processing environment

Operating environment: macOS
Python version: 3.14.6
Pandas version: 3.0.3

Processing method:
Chunk-based CSV processing.

Batch size: 100,000 rows.

The required columns were read from every batch
until the end of the source file.

Malformed records were not silently skipped.

## 6. Reproduction instructions

Clone or download the GitHub repository.

Download the original CFPB dataset separately.

Create a data folder at the repository root and
place the extracted CSV at:

data/complaints.csv

Install the required Python dependency:

python3 -m pip install pandas==3.0.3

Run these commands from the repository root,
in the following order:

python3 analysis/verify_dataset.py

python3 analysis/analyse_outcomes.py

python3 analysis/independent_check.py

## 7. Expected output files

analysis/dataset_verification.json
analysis/outcome_analysis.json
analysis/issue_outcomes.csv
analysis/independent_check.json

Expected results for the original downloaded snapshot:

- Full records: 19,852,861.
- Filtered records: 202,645.
- Timely complaints: 199,149.
- Timely explanation-only complaints: 177,172.
- Timely recorded relief complaints: 20,196.
- Independent count comparisons: 5/5 passed.

The CFPB database changes over time. A later
download may produce different results.

Exact reproduction requires the original snapshot.

## 8. Metric definitions

The original pre-analysis definitions are preserved
in metric-definition.md.

Timely-response rate:
Timely complaints / complaints with known timely
status x 100.

Explanation-only rate among timely complaints:
Timely complaints closed with explanation /
all timely complaints x 100.

Recorded relief rate among timely complaints:
Timely complaints closed with monetary or
non-monetary relief / all timely complaints x 100.

Issue-level rates use the corresponding issue-level
denominator.

## 9. Limitations

- Timely responses do not establish timely resolution.
- Explanation-only closure does not prove poor service.
- Recorded relief does not guarantee satisfaction.
- Complaint records are not representative of all
  customers or transactions.
- Historical complaint classifications may differ.
- Management pressure, metric gaming and inadequate
  escalation cannot be established as causal findings.
- Complaint narratives are absent from this snapshot
  and must be obtained separately.

## 10. Privacy and data publication

The raw dataset is retained locally.

The public GitHub repository contains analysis
scripts and aggregated outputs rather than the
complete raw complaint database.

No individual complaint IDs or postal codes will
be displayed on the public dashboard.

Small-group results must be reviewed before publication.

The proposed human escalation feature will be
clearly labelled as a simulation.

## 11. Evidence traceability

Initial hunch commit: d2952f3
Pre-analysis metric definition commit: e55c9cd
Full analysis commit: 59ec77a
Insight register commit: ee64982
Claim register commit: 3ca6c75

Supporting evidence:

- insight-register.md
- claim-register.md
- dataset_verification.json
- outcome_analysis.json
- independent_check.json
- issue_outcomes.csv

All findings remain subject to the stated
methodological limitations.
