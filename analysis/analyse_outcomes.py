from pathlib import Path
from collections import Counter
import pandas as pd
import json

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "complaints.csv"
PRODUCT = "Money transfer, virtual currency, or money service"

columns = [
    "Product",
    "Issue",
    "Timely response?",
    "Company response to consumer",
    "Date received"
]

counts = Counter()
years = Counter()
total = 0
selected_total = 0
all_timely = Counter()

print("BEYOND SPEED - OUTCOME ANALYSIS", flush=True)

for chunk in pd.read_csv(
    SOURCE,
    usecols=columns,
    dtype=str,
    chunksize=100000,
    keep_default_na=False,
    on_bad_lines="error"
):
    total += len(chunk)
    all_timely.update(chunk["Timely response?"])

    selected = chunk.loc[chunk["Product"] == PRODUCT]
    selected_total += len(selected)

    grouped = selected.groupby([
        "Issue",
        "Timely response?",
        "Company response to consumer"
    ]).size()

    for key, value in grouped.items():
        counts[key] += int(value)

    years.update(selected["Date received"].str[:4])

    if total % 1000000 == 0:
        print(f"Processed: {total:,}", flush=True)

verification = json.loads(
    (ROOT / "analysis" / "dataset_verification.json")
    .read_text()
)

assert total == verification["total_rows"]
assert selected_total == verification["filtered_rows"]
assert sum(counts.values()) == selected_total

RELIEF = {
    "Closed with monetary relief",
    "Closed with non-monetary relief"
}

def percentage(n, d):
    return round(100 * n / d, 4) if d else None

def calculate(issue=None):
    rows = [
        (timely, response, n)
        for (i, timely, response), n in counts.items()
        if issue is None or i == issue
    ]

    total = sum(n for t, r, n in rows)

    yes = sum(n for t, r, n in rows if t == "Yes")
    no = sum(n for t, r, n in rows if t == "No")

    explanation = sum(
        n for t, r, n in rows
        if t == "Yes" and r == "Closed with explanation"
    )

    relief = sum(
        n for t, r, n in rows
        if t == "Yes" and r in RELIEF
    )

    return {
        "total": total,
        "timely": yes,
        "not_timely": no,
        "unknown_timeliness": total - yes - no,
        "timely_rate": percentage(yes, yes + no),
        "timely_explanation_only": explanation,
        "timely_recorded_relief": relief,
        "timely_other": yes - explanation - relief,
        "explanation_rate_among_timely":
            percentage(explanation, yes),
        "relief_rate_among_timely":
            percentage(relief, yes)
    }

overall = calculate()

issues = [
    {"issue": issue, **calculate(issue)}
    for issue in sorted({key[0] for key in counts})
]

issues.sort(key=lambda x: x["total"], reverse=True)

result = {
    "source": "complaints.csv",
    "product_filter": PRODUCT,
    "full_dataset_rows": total,
    "filtered_rows": selected_total,
    "full_database_timely_counts": dict(all_timely),
    "year_counts": dict(sorted(years.items())),
    "overall": overall,
    "issue_results": issues
}

output = ROOT / "analysis" / "outcome_analysis.json"

output.write_text(
    json.dumps(result, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

pd.DataFrame(issues).to_csv(
    ROOT / "analysis" / "issue_outcomes.csv",
    index=False
)

print("\nFINAL OUTCOME ANALYSIS")
print("=" * 50)
print(json.dumps(overall, indent=2))

print("\nOUTCOMES BY ISSUE")
print("=" * 50)

for row in issues:
    print(
        f"{row['issue']}: "
        f"{row['total']:,} complaints | "
        f"Explanation-only among timely: "
        f"{row['explanation_rate_among_timely']}% | "
        f"Relief among timely: "
        f"{row['relief_rate_among_timely']}%"
    )

print("\nResults saved successfully.")
