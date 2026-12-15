# Beyond Speed - Historical customer narratives

Source: [CFPB historical narratives archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/). Archive file: `CCDB_Export_20_July_2026.zip`; member: `CCDB_Export_20_July_2026.csv`. Downloaded 15 December 2026.

## Method
Python standard CSV reader, UTF-8 with BOM handling, streamed from ZIP. Exact Product filter: Money transfer, virtual currency, or money service. Count nonblank Consumer complaint narrative values after trimming whitespace; then select Timely response? = Yes and Company response to consumer = Closed with explanation.

- Archive records: 672,036
- Filtered records: 3,474
- Nonblank narratives: 781
- Timely explanation-only narratives: 652

Three purposively selected examples cover fraud, wallet restrictions and pending transactions. They illustrate possible leadership responses, not prevalence or causal effects. No random sampling or systematic thematic coding was conducted. The examples are consumer allegations, not verified events. Recorded closure does not establish satisfaction or resolution quality. The original quantitative dataset and calculations are unchanged. Public summaries omit company names, complaint IDs, exact monetary amounts and raw narrative text. Retain the source archive privately; do not publish it.
