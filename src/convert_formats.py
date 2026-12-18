import csv, json, os, time
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

CSV_PATH = "sales_2026201178.csv"

def load_clean_df(path):
    rows = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            raw = (r["amount"] or "").strip().replace(",", ".")
            r["amount"] = float(raw)
            r["id"] = int(r["id"])
            rows.append(r)
    return pd.DataFrame(rows)

def avg_time(fn, runs=3):
    vals = []
    for _ in range(runs):
        t0 = time.perf_counter()
        fn()
        vals.append(time.perf_counter() - t0)
    return sum(vals) / len(vals)

df = load_clean_df(CSV_PATH)
table = pa.Table.from_pandas(df, preserve_index=False)

# 1. JSON Lines
def write_jsonl():
    with open("sales.jsonl", "w", encoding="utf-8") as f:
        for rec in df.to_dict(orient="records"):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

def read_jsonl_all():
    with open("sales.jsonl", "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f]

def read_jsonl_amount():
    with open("sales.jsonl", "r", encoding="utf-8") as f:
        return [json.loads(line)["amount"] for line in f]

# 2. Parquet (snappy)
def write_snappy():
    pq.write_table(table, "sales_snappy.parquet", compression="snappy")

def read_snappy_all():
    return pq.read_table("sales_snappy.parquet")

def read_snappy_amount():
    return pq.read_table("sales_snappy.parquet", columns=["amount"])

# 3. Parquet (zstd)
def write_zstd():
    pq.write_table(table, "sales_zstd.parquet", compression="zstd")

def read_zstd_all():
    return pq.read_table("sales_zstd.parquet")

def read_zstd_amount():
    return pq.read_table("sales_zstd.parquet", columns=["amount"])

specs = [
    ("jsonl", "sales.jsonl", write_jsonl, read_jsonl_all, read_jsonl_amount),
    ("parquet_snappy", "sales_snappy.parquet", write_snappy, read_snappy_all, read_snappy_amount),
    ("parquet_zstd", "sales_zstd.parquet", write_zstd, read_zstd_all, read_zstd_amount),
]

for name, path, w_fn, r_all, r_amt in specs:
    w_t = avg_time(w_fn)
    r_all_t = avg_time(r_all)
    r_amt_t = avg_time(r_amt)
    size_mb = os.path.getsize(path) / (1024 ** 2)
    print(f"{name:14} | {size_mb:6.2f} MB | write={w_t:.2f}s | read_all={r_all_t:.2f}s | read_amount={r_amt_t:.2f}s")
