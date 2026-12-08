from __future__ import annotations

import pandas as pd

from src.pii import mask_email, mask_mpan


def curate_settlements(raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = raw.copy()
    df["settlement_id"] = df["settlement_id"].astype(str).str.strip()
    df["mpan"] = df["mpan"].astype(str).str.strip()
    df["region"] = df["region"].astype(str).str.upper().str.strip()
    df["kwh"] = pd.to_numeric(df["kwh"], errors="coerce")
    df["imbalance_gbp"] = pd.to_numeric(df["imbalance_gbp"], errors="coerce")
    df["settled_at"] = pd.to_datetime(df["settled_at"], errors="coerce", utc=True)

    reject_mask = (
        df["settlement_id"].eq("")
        | df["mpan"].eq("")
        | df["kwh"].isna()
        | (df["kwh"] < 0)
        | df["imbalance_gbp"].isna()
        | df["settled_at"].isna()
    )
    rejects = df.loc[reject_mask].copy()
    rejects["reject_reason"] = "schema_or_volume"

    good = df.loc[~reject_mask].drop_duplicates(subset=["settlement_id"], keep="last").copy()
    good["contact_email"] = good["contact_email"].map(mask_email)
    good["mpan"] = good["mpan"].map(mask_mpan)
    good["ingest_year"] = good["settled_at"].dt.year
    good["ingest_month"] = good["settled_at"].dt.month
    good["ingest_day"] = good["settled_at"].dt.day
    return good, rejects
