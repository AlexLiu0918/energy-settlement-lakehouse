from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from src.transform import curate_settlements

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data" / "sample" / "settlements.csv"
CURATED = ROOT / "data" / "curated" / "fact_settlements.parquet"
REJECTS = ROOT / "data" / "rejects" / "settlement_rejects.parquet"
REPORT = ROOT / "data" / "reports" / "dq_report.json"


def main() -> None:
    raw = pd.read_csv(SAMPLE)
    curated, rejects = curate_settlements(raw)

    CURATED.parent.mkdir(parents=True, exist_ok=True)
    REJECTS.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    curated.to_parquet(CURATED, index=False)
    rejects.to_parquet(REJECTS, index=False)

    report = {
        "raw_rows": int(len(raw)),
        "curated_rows": int(len(curated)),
        "rejected_rows": int(len(rejects)),
        "pass_rate": float(len(curated) / len(raw)) if len(raw) else 0.0,
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Curated {report['curated_rows']} settlements; rejected {report['rejected_rows']}.")


if __name__ == "__main__":
    main()
