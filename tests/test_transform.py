import pandas as pd

from src.transform import curate_settlements


def test_curate_masks_pii_and_rejects_bad_rows():
    raw = pd.read_csv("data/sample/settlements.csv")
    curated, rejects = curate_settlements(raw)

    assert len(rejects) >= 1
    assert curated["contact_email"].str.contains(r"\*").all()
    assert curated["mpan"].str.startswith("mpan_").all()
    assert (curated["kwh"] >= 0).all()
    assert curated["settlement_id"].is_unique
