# Resolution Quality: Pre-Analysis Metric Definition

Date: 14 December 2026
Project: Beyond Speed
Seat: Head of Customer Operations

## 1. Purpose

This project investigates whether a timeliness-focused
complaint-handling target may conceal differences in
recorded complaint outcomes across the digital payments
and money services segment.

## 2. Dataset and Scope

Source: CFPB Consumer Complaint Database (open data).

Product filter:
Money transfer, virtual currency, or money service

The analysis represents complaints across firms in the
selected segment, not the internal performance of one
specific company.

All records matching the selected product filter will
be analysed, subject to documented data-quality checks.

## 3. Resolution Quality Proxy

The CFPB dataset does not directly measure resolution
quality or customer satisfaction.

The "Company response to consumer" field will therefore
be used as an indirect indicator of recorded outcomes.

Classification:

- Closed with monetary relief: monetary relief.
- Closed with non-monetary relief: non-monetary relief.
- Closed with explanation: explanation-only response.
- Other categories: reported separately.
- Missing responses: reported as unknown.

Recorded relief combines monetary and non-monetary
relief categories.

## 4. Primary Metrics

A. Timely Response Rate

Number of complaints marked timely (Yes), divided by
the number with a known Yes or No timely-response
status, multiplied by 100.

B. Explanation-Only Rate Among Timely Complaints

Number of timely complaints closed with explanation,
divided by all timely complaints, multiplied by 100.

C. Recorded Relief Rate Among Timely Complaints

Number of timely complaints closed with monetary or
non-monetary relief, divided by all timely complaints,
multiplied by 100.

D. Issue-Level Outcome Comparison

Compare explanation-only and recorded relief rates
among timely complaints across issue categories,
with particular attention to fraud and frozen-account
complaints where identifiable.

Report counts alongside percentages.

## 5. Primary Hidden Figure

The percentage of timely complaints closed with
explanation only, grouped by complaint issue.

This measure investigates differences that an aggregate
timely-response rate may conceal.

## 6. Limitations

- Timely response does not establish timely resolution.
- Explanation-only does not necessarily mean poor service.
- Recorded relief does not guarantee customer satisfaction.
- The dataset cannot directly establish management
  pressure, automation, employee workload, premature
  closure or the effectiveness of human escalation.
- Complaint records are not necessarily representative
  of all customers or all transactions.
- Historical complaint narratives will be sourced
  separately and used as qualitative evidence.
- Consumer disputed status will not be used because
  its historical coverage is limited.

## 7. Privacy

The public dashboard will not display figures about
fewer than three people. Because complaint records
do not establish unique customer counts, this limitation
will be acknowledged and potentially identifying
breakdowns will be avoided.

## 8. Pre-Analysis Commitment

These metric definitions are established before
examining the dataset or calculating results.

The original definitions will be preserved regardless
of whether the findings support or contradict the hunch.

Any necessary methodological clarification will be
documented transparently without silently changing
the original definitions.
