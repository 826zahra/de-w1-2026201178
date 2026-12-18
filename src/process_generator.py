import csv, time, tracemalloc
from collections import defaultdict

PATH = "sales_2026201178.csv"

def read_rows(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            yield row

tracemalloc.start()
t0 = time.perf_counter()

totals = defaultdict(float)
bad_count = 0
row_count = 0

for row in read_rows(PATH):
    row_count += 1
    raw = (row["amount"] or "").strip()
    try:
        val = float(raw)
    except ValueError:
        bad_count += 1
        val = float(raw.replace(",", "."))
    totals[(row["category"], row["store"])] += val

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"Rows: {row_count}, bad amount rows: {bad_count}")
print(f"Time: {elapsed:.2f}s, Peak RAM: {peak / (1024**2):.2f} MB")
for (cat, store), total in sorted(totals.items())[:10]:
    print(f"  {cat} | {store}: {total:.2f}")
