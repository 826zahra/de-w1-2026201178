\# Qərar Jurnalı — ID: 2026201178



1\. \*\*Aqreqasiya üsulu:\*\* DuckDB seçildi (0.23s). Alternativlər: Python generator (12.27s) və pandas `chunksize` (4.68s, 50.44 MB). Səbəb: 1,128,582 sətirdə ən sürətli nəticə verir.

2\. \*\*Saxlama formatı:\*\* Parquet (zstd) seçildi (5.47 MB, tam oxuma 0.07s). Alternativlər: Parquet (snappy, 8.80 MB) və JSON Lines (109.94 MB). Səbəb: ən kiçik ölçü və ən sürətli sütunlu oxuma.

3\. \*\*Vergüllü `amount` emalı:\*\* Oxuma zamanı `","` → `"."` əvəzləməsi seçildi (3,401 sətir). Alternativ: həmin sətirləri silmək. Səbəb: məlumat itkisinin qarşısını almaq.



