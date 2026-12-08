# Energy Settlement Lakehouse

UK-style energy **meters + tariffs + settlements**: CSV/API/SQL ingest → raw landing → schema enforcement, dedupe, PII masking, reject tables → day-partitioned curated Parquet → catalog-style business queries.

## Architecture

```text
┌─────────────┐  ┌──────────────┐  ┌────────────────┐
│ CSV meters  │  │ Tariff API   │  │ SQL settlements│
└──────┬──────┘  └──────┬───────┘  └───────┬────────┘
       │                │                  │
       └────────────────┴────────┬─────────┘
                                 ▼
                         raw landing zone
                      (year/month/day prefixes)
                                 │
                                 ▼
                      transform (pandas / Spark-style)
                 schema + dedupe + PII mask + DQ
                    ┌────────────┴────────────┐
                    ▼                         ▼
           curated parquet               reject zone
           (partitioned y/m/d)          (bad records)
                    │
                    ▼
           catalog views ──► settlement / imbalance SQL
```

## Quick start

```bash
pip install -r requirements.txt
python -m src.run_pipeline
pytest
```

Curated tables: `data/curated/`. Rejects and DQ: `data/rejects/`, `data/reports/`.
