import csv, time, tracemalloc
from collections import defaultdict
import duckdb
import pandas as pd

CSV_PATH = "sales_2026201178.csv"

def measure(fn):
    tracemalloc.start()
    t0 = time.perf_counter()
    res = fn()
    dt = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, dt, peak / (1024 ** 2)

def run_generator():
    totals = defaultdict(float)
    with open(CSV_PATH, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            val = float((row["amount"] or "").strip().replace(",", "."))
            totals[(row["category"], row["store"])] += val
    return dict(totals)

def run_pandas_chunks():
    totals = defaultdict(float)
    for chunk in pd.read_csv(CSV_PATH, chunksize=100_000, dtype={"amount": str}):
        amt = pd.to_numeric(chunk["amount"].str.replace(",", ".", regex=False), errors="raise")
        grp = amt.groupby([chunk["category"], chunk["store"]]).sum()
        for (cat, store), val in grp.items():
            totals[(cat, store)] += float(val)
    return dict(totals)

def run_duckdb():
    con = duckdb.connect()
    rows = con.execute("""
        SELECT category, store, SUM(CAST(REPLACE(amount, ',', '.') AS DOUBLE)) AS total
        FROM read_csv_auto(?, all_varchar=true)
        GROUP BY category, store
    """, [CSV_PATH]).fetchall()
    return {(c, s): float(t) for c, s, t in rows}

for name, fn in [("generator", run_generator), ("pandas_chunksize", run_pandas_chunks), ("duckdb", run_duckdb)]:
    res, dt, peak = measure(fn)
    print(f"{name:17} | time={dt:.2f}s | peak_ram={peak:.2f} MB | groups={len(res)}")
