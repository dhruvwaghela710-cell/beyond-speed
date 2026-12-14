# Beyond Speed — Claim Verification Register

Date: 14 December 2026
Seat: Head of Customer Operations
Analysis commit: 59ec77a

## Purpose

This register tests published statements, initial
assumptions and AI-generated numerical claims against
the available evidence.

The verdicts distinguish measurable findings from
interpretations and unsupported causal explanations.

## C01 — Published CFPB timeliness claim

### Original claim

"99% of complaints sent to companies get timely responses"

Source: CFPB Consumer Complaint Database webpage.
https://www.consumerfinance.gov/data-research/consumer-complaints/

Accessed: 14 December 2026.

### Test method

Population: Full downloaded complaint database.
Filter: Known timely-response status (Yes or No).

Numerator: 19,736,346 timely complaints.
Denominator: 19,852,861 complaints.

Calculation:
19736346 / 19852861 * 100

Result: 99.4131%, or 99.41%.

### Verdict

HOLDS for the downloaded database when rounded to
the nearest whole percentage.

The exact population and reporting period underlying
the published headline have not been independently
established.

### Additional segment comparison

Selected product:
Money transfer, virtual currency, or money service

Numerator: 199,149 timely complaints.
Denominator: 202,645 selected complaints.

Result: 98.2748%, or 98.27%.

The selected segment's timely-response rate is
approximately 1.14 percentage points below the
full database rate.

### Leadership implication

A headline statistic across all financial products
should not substitute for segment-specific monitoring.

### Evidence

- outcome_analysis.json
- analyse_outcomes.py
- CFPB webpage screenshot

---

## C02 — Comparative fraud hypothesis

### Original assumption

The original hunch suspects that fraud and frozen-account
complaints are more likely to receive explanation-only
responses rather than recorded relief.

Source: hunch.md, committed before data analysis.
Hunch commit: d2952f3.

### Testable interpretation

Among timely complaints, fraud or scam complaints
have a higher explanation-only rate than all other
issue categories combined.

This comparative interpretation is specified here
after the initial analysis and is not presented as
a preregistered statistical test.

### Test method

Apply the committed product filter.
Restrict records to Timely response? = Yes.

Fraud or scam:

Numerator: 43,525 explanation-only complaints.
Denominator: 49,044 timely complaints.

Calculation:
43525 / 49044 * 100

Result: 88.7468%, or 88.75%.

All other issues:

Numerator: 177,172 - 43,525 = 133,647.
Denominator: 199,149 - 49,044 = 150,105.

Calculation:
133647 / 150105 * 100

Result: 89.0357%, or 89.04%.

Difference: approximately -0.29 percentage points.

### Verdict

DOES NOT HOLD for the comparative interpretation.

Fraud complaints have a slightly lower explanation-only
rate than all other complaint types combined.

However, explanation-only responses remain much more
common than recorded relief within fraud complaints.

The original hunch is therefore only partly supported.

### Limitations

Frozen-account complaints cannot be precisely isolated
because all selected Sub-issue values are empty.

Management pressure, premature closure and inadequate
human escalation cannot be established from these
quantitative records alone.

### Leadership implication

Do not prioritise fraud complaints solely because
of the original assumption. Use recorded outcomes,
customer circumstances and additional qualitative
evidence to guide review.

### Evidence

- hunch.md
- outcome_analysis.json
- issue_outcomes.csv
- independent_check.json

---

## C03 — Verification of an AI-generated calculation

### Original AI claim

The initial ChatGPT interpretation of the dataset
reported an overall explanation-only rate of 88.72%.

Source: Project ChatGPT conversation,
14 December 2026.

### Test method

Numerator: 179,797 complaints closed with explanation.
Denominator: 202,645 selected complaints.

Calculation:
179797 / 202645 * 100

Result: 88.7251104%.

Correctly rounded to two decimal places: 88.73%.

### Verdict

DOES NOT HOLD at the stated two-decimal precision.

The original AI-generated percentage was incorrect
by 0.01 percentage points.

### Correction

Use 88.73% for the overall explanation-only rate.

Do not confuse this measure with the explanation-only
rate among timely complaints:

177172 / 199149 * 100 = 88.96%.

These measures have different denominators.

The AI subsequently corrected the rounding error
in the project conversation.

### Leadership implication

AI-generated figures should be independently checked
before being included in management reports.

Although this numerical difference is small, accurate
denominators and consistent rounding are essential
for reproducible evidence.

### Evidence

- dataset_verification.json
- outcome_analysis.json
- Original AI conversation and subsequent correction

---

## Overall conclusion

The claim tests demonstrate the importance of
segment-specific analysis, challenging initial
assumptions and checking AI-generated calculations.

The evidence supports investigating a balanced
complaint-handling scorecard, but it does not establish
that explanation-only responses are unsuccessful
resolutions.

Any proposed human escalation intervention should
be evaluated through a controlled operational pilot.

Final decisions remain with authorised human reviewers
and the board.
