\# Həftə 1 Hesabatı — ID: 2026201178



\## 1. Data

\- Fayl: `sales\_2026201178.csv`

\- Sətir sayı: 1,128,582

\- Ölçü: 45.90 MB (48,134,640 bayt)



\## 2. Generator emalı

\- `amount` sütununda ədədə çevrilməyən sətir sayı: 3,401 (vergül ilə yazılmış onluq kəsrlər; `.replace(",", ".")` ilə düzəldilib)

\- İcra vaxtı: 22.21s, Pik RAM: 0.08 MB



\## 3. Format müqayisəsi (3 ölçmənin ortası)

| Format | Ölçü | Yazma | Tam oxuma | Yalnız `amount` |

| :--- | :--- | :--- | :--- | :--- |

| JSON Lines | 109.94 MB | 13.56s | 5.36s | 5.05s |

| Parquet (snappy) | 8.80 MB | 0.45s | 0.27s | 0.01s |

| Parquet (zstd) | 5.47 MB | 0.54s | 0.07s | 0.01s |



\- \*\*Ən səmərəli format:\*\* Parquet (zstd) — 5.47 MB (CSV-dən \~8.4x, JSONL-dən \~20x kiçik), tam oxuma 0.07s.



\## 4. Üç üsulun müqayisəsi (`category × store`, 24 qrup)

\- Generator: 12.27s, 0.08 MB

\- pandas (`chunksize`): 4.68s, 50.44 MB

\- DuckDB: 0.23s, 0.01 MB (Python `tracemalloc` ölçümü)



\## 5. Qısa cavablar

\- \*\*`store` sütununda vergül:\*\* `csv.writer` `"Bakı, Nərimanov"` dəyərini dırnaq içində yazdığı üçün sütun sürüşməsi baş vermir.

\- \*\*Sətirlərin təsiri:\*\* 3,401 sətir (təxminən 0.3%) düzəldilməsəydi, həm generator/pandas-da xəta verər, həm də cəmlər natamam olardı.

\- \*\*Alətlər:\*\* `DuckDB` və `Parquet` sütunlu oxuma sayəsində böyük CSV-ni dəfələrlə sürətli analiz edir.



