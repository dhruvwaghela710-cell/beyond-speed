from pathlib import Path
import pandas as pd
import json
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "complaints.csv"
OUTPUT = ROOT / "analysis" / "dataset_verification.json"

PRODUCT = "Money transfer, virtual currency, or money service"
CHUNK_SIZE = 100000

required = [
    "Complaint ID",
    "Date received",
    "Product",
    "Sub-product",
    "Issue",
    "Sub-issue",
    "Company response to consumer",
    "Timely response?"
]

columns = pd.read_csv(SOURCE, nrows=0).columns.tolist()

missing_columns = set(required) - set(columns)
if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

total_rows = 0
filtered_rows = 0
product_counts = Counter()
issue_counts = Counter()
response_counts = Counter()
timely_counts = Counter()
missing_values = Counter()
seen_ids = set()
duplicate_ids = 0

print("BEYOND SPEED - DATASET VERIFICATION")
print("=" * 50)
print("Python:", sys.version.split()[0])
print("Pandas:", pd.__version__)
print("Source:", SOURCE.name)
print("Columns:", len(columns))
print("Processing complete dataset...")
print()

for chunk in pd.read_csv(
    SOURCE,
    usecols=required,
    dtype=str,
    chunksize=CHUNK_SIZE,
    keep_default_na=False,
    on_bad_lines="error"
):
    total_rows += len(chunk)

    product_counts.update(chunk["Product"])

    selected = chunk.loc[chunk["Product"] == PRODUCT]
    filtered_rows += len(selected)

    issue_counts.update(selected["Issue"])
    response_counts.update(
        selected["Company response to consumer"]
    )
    timely_counts.update(selected["Timely response?"])

    for col in required:
        missing_values[col] += int(
            selected[col].str.strip().eq("").sum()
        )

    for cid in selected["Complaint ID"]:
        if cid.strip():
            if cid in seen_ids:
                duplicate_ids += 1
            seen_ids.add(cid)

    print(
        f"Processed: {total_rows:,} | "
        f"Matched: {filtered_rows:,}",
        flush=True
    )

results = {
    "source_file": SOURCE.name,
    "source_size_bytes": SOURCE.stat().st_size,
    "python_version": sys.version.split()[0],
    "pandas_version": pd.__version__,
    "total_rows": total_rows,
    "total_columns": len(columns),
    "column_names": columns,
    "product_filter": PRODUCT,
    "filtered_rows": filtered_rows,
    "excluded_rows": total_rows - filtered_rows,
    "minimum_50000_met": filtered_rows >= 50000,
    "distinct_nonempty_complaint_ids": len(seen_ids),
    "duplicate_id_occurrences": duplicate_ids,
    "missing_values_filtered": dict(missing_values),
    "product_counts": dict(product_counts.most_common()),
    "issue_counts_filtered": dict(issue_counts.most_common()),
    "response_counts_filtered": dict(response_counts),
    "timely_counts_filtered": dict(timely_counts)
}

with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print()
print("=" * 50)
print("FINAL DATASET VERIFICATION")
print("=" * 50)
print(f"Original rows: {total_rows:,}")
print(f"Original columns: {len(columns)}")
print(f"Filtered rows: {filtered_rows:,}")
print(f"Excluded rows: {total_rows-filtered_rows:,}")
print(f"Distinct nonempty IDs: {len(seen_ids):,}")
print(f"Duplicate ID occurrences: {duplicate_ids:,}")
print("50,000 minimum:", "PASS" if filtered_rows >= 50000 else "FAIL")

print("\nTOP 10 COMPLAINT ISSUES:")
for issue, count in issue_counts.most_common(10):
    print(f"{issue}: {count:,}")

print("\nResults saved to:", OUTPUT.relative_to(ROOT))
