# Beyond Speed — Insight Register

Date: 14 December 2026
Seat: Head of Customer Operations
Source: CFPB Consumer Complaint Database
Downloaded: 14 December 2026

## Analysis scope

Original records: 19,852,861
Original columns: 15
Filtered records: 202,645
Excluded records: 19,650,216
Duplicate filtered complaint IDs: 0

Product filter:
Money transfer, virtual currency, or money service

Selected records cover years 2017–2026.
The 2026 reporting year is incomplete.

All findings describe complaints across firms in the
selected product category, not one company's performance.

All percentages are rounded to two decimal places.

## Reproducible evidence

- Raw source: data/complaints.csv
- Dataset checks: verify_dataset.py
- Dataset results: dataset_verification.json
- Outcome calculations: analyse_outcomes.py
- Saved results: outcome_analysis.json
- Issue-level results: issue_outcomes.csv
- Independent method: independent_check.py
- Independent results: independent_check.json
- Analysis commit: 59ec77a

## F01 — High aggregate timeliness

Numerator: 199,149 timely complaints.
Denominator: 202,645 complaints with known timeliness.
Calculation: 199149 / 202645 * 100
Result: 98.27%.

Source: outcome_analysis.json, overall.
Independent verification: PASS.

Interpretation:
The segment records a high timely-response rate.
However, responding within a deadline does not establish
successful complaint resolution.

Leadership implication:
Retain timeliness as an operational measure but examine
recorded outcomes alongside it.

## F02 — The primary hidden figure

Numerator: 177,172 timely complaints closed with explanation.
Denominator: 199,149 timely complaints.
Calculation: 177172 / 199149 * 100
Result: 88.96%.

Source: outcome_analysis.json, overall.
Independent verification: PASS.

Interpretation:
Most timely complaints were recorded as closed with
explanation rather than a recorded relief category.

Leadership implication:
The board should investigate whether timeliness alone
provides sufficient oversight of complaint handling.

Limitation:
Explanation-only closure does not necessarily mean
an unsuccessful or unfair resolution.

## F03 — Recorded relief among timely complaints

Numerator: 20,196 timely complaints closed with
monetary or non-monetary relief.
Denominator: 199,149 timely complaints.
Calculation: 20196 / 199149 * 100
Result: 10.14%.

Source: outcome_analysis.json, overall.
Independent verification: PASS.

Interpretation:
Recorded relief represents a much smaller proportion
of timely complaints than explanation-only responses.

Leadership implication:
Introduce recorded-outcome monitoring alongside timeliness,
without assuming every complaint requires compensation.

## F04 — Other transaction problems

Filter: Issue = Other transaction problem.
Timely complaints: 72,740.
Timely explanation-only complaints: 69,070.
Calculation: 69070 / 72740 * 100
Result: 94.95%.

Source: outcome_analysis.json and issue_outcomes.csv.
Independently reproduced using the standard CSV library.

Interpretation:
The explanation-only rate is approximately 5.99
percentage points above the overall segment rate.

Leadership implication:
Include this high-volume category in a proposed
complaint-quality review pilot.

Limitation:
The broad issue category may contain different
types of customer problems.

## F05 — Evidence challenging the original hunch

Filter: Issue = Fraud or scam.
Timely complaints: 49,044.
Timely explanation-only complaints: 43,525.
Calculation: 43525 / 49044 * 100
Result: 88.75%.

Comparison group: All other timely complaints.
Numerator: 133,647.
Denominator: 150,105.
Result: 89.04%.

Source: outcome_analysis.json and independent_check.json.

Interpretation:
Fraud complaints have a slightly lower explanation-only
rate than all other issues combined.

The comparative interpretation of the original fraud
hunch is therefore not supported.

However, explanation-only responses remain substantially
more common than recorded relief within fraud complaints.

Leadership implication:
Do not prioritise review solely on the original assumption.
Use evidence and customer circumstances to guide review.

## F06 — Digital wallet fund access

Filter: Issue = Trouble accessing funds in your
mobile or digital wallet.

Timely complaints: 8,735.
Timely recorded relief: 1,584.
Calculation: 1584 / 8735 * 100
Result: 18.13%.

Source: outcome_analysis.json and issue_outcomes.csv.

Interpretation:
Recorded relief is approximately 7.99 percentage points
higher than the overall segment rate.

Leadership implication:
Different complaint types require differentiated
management oversight.

Limitation:
This issue category cannot be treated as an exact
measure of frozen-account complaints.

## F07 — Scale of fraud complaints

Numerator: 50,028 fraud or scam complaints.
Denominator: 202,645 filtered complaints.
Calculation: 50028 / 202645 * 100
Result: 24.69%.

Source: dataset_verification.json and outcome_analysis.json.

Interpretation:
Approximately one in four selected complaints is
categorised as fraud or scam.

Leadership implication:
Fraud handling remains an important operational priority
even though the original comparative hunch is not supported.

## Numerical verification

Five independent count comparisons passed:

1. Full dataset rows: 19,852,861.
2. Filtered complaints: 202,645.
3. Timely complaints: 199,149.
4. Timely explanation-only: 177,172.
5. Timely recorded relief: 20,196.

Method: Python standard CSV library compared with pandas.

## Limitations and safeguards

- Complaint IDs are not unique customer identifiers.
- Timeliness does not measure resolution duration.
- Recorded relief does not guarantee satisfaction.
- Explanation-only closure does not prove poor service.
- All selected Sub-issue values are empty.
- Frozen-account complaints cannot be precisely isolated.
- Management pressure and metric gaming are possible
  explanations, not proven causal findings.
- Historical complaint narratives are required for
  additional qualitative stakeholder evidence.
- The selected category is broader than digital payments.
- Historical alternative product labels are excluded
  under the original exact-match product filter.

## Provisional leadership interpretation

The evidence supports investigating a balanced
complaint-handling scorecard rather than relying
exclusively on timeliness.

A human escalation route should be considered as a
proposed intervention, with its effectiveness evaluated
through a controlled operational pilot.

The board and authorised human reviewers retain
responsibility for final decisions.
