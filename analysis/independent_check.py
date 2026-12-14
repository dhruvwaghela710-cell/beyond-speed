import csv
import json
import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "complaints.csv"

PRODUCT = "Money transfer, virtual currency, or money service"
RELIEF = {
    "Closed with monetary relief",
    "Closed with non-monetary relief"
}

csv.field_size_limit(sys.maxsize)

counts = Counter()

print("BEYOND SPEED - INDEPENDENT CHECK", flush=True)
print("Method: Python standard CSV library", flush=True)

with SOURCE.open(
    encoding="utf-8-sig", newline=""
) as f:
    reader = csv.DictReader(f)

    for row in reader:
        counts["full_rows"] += 1

        if row["Product"] != PRODUCT:
            continue

        counts["filtered_rows"] += 1

        if row["Timely response?"] != "Yes":
            continue

        counts["timely"] += 1

        response = row["Company response to consumer"]
        issue = row["Issue"]

        if response == "Closed with explanation":
            counts["timely_explanation_only"] += 1

        if response in RELIEF:
            counts["timely_recorded_relief"] += 1

        if issue == "Fraud or scam":
            counts["fraud_timely"] += 1

            if response == "Closed with explanation":
                counts["fraud_explanation"] += 1

        if issue == "Other transaction problem":
            counts["transaction_timely"] += 1

            if response == "Closed with explanation":
                counts["transaction_explanation"] += 1

original = json.loads(
    (ROOT / "analysis" / "outcome_analysis.json")
    .read_text()
)

overall = original["overall"]

checks = {
    "Full dataset rows": (
        counts["full_rows"],
        original["full_dataset_rows"]
    ),
    "Filtered rows": (
        counts["filtered_rows"],
        original["filtered_rows"]
    ),
    "Timely complaints": (
        counts["timely"],
        overall["timely"]
    ),
    "Timely explanation-only": (
        counts["timely_explanation_only"],
        overall["timely_explanation_only"]
    ),
    "Timely recorded relief": (
        counts["timely_recorded_relief"],
        overall["timely_recorded_relief"]
    )
}

results = []

print("\nINDEPENDENT VERIFICATION RESULTS")
print("=" * 50)

for name, (actual, expected) in checks.items():
    passed = actual == expected

    results.append({
        "check": name,
        "independent_count": actual,
        "pandas_count": expected,
        "match": passed
    })

    print(
        f"{name}: {actual:,} vs {expected:,} | "
        f"{'PASS' if passed else 'FAIL'}"
    )

print("\nADDITIONAL ISSUE CHECKS")

for name, numerator, denominator in [
    (
        "Fraud or scam",
        counts["fraud_explanation"],
        counts["fraud_timely"]
    ),
    (
        "Other transaction problem",
        counts["transaction_explanation"],
        counts["transaction_timely"]
    )
]:
    rate = 100 * numerator / denominator if denominator else None
    print(name, numerator, denominator, rate)

output = {
    "method": "Python standard CSV library",
    "source": "complaints.csv",
    "product_filter": PRODUCT,
    "counts": dict(counts),
    "checks": results,
    "all_checks_passed": all(
        item["match"] for item in results
    )
}

(ROOT / "analysis" / "independent_check.json").write_text(
    json.dumps(output, indent=2),
    encoding="utf-8"
)

print("\nAll checks passed:", output["all_checks_passed"])
print("Results saved successfully.")
