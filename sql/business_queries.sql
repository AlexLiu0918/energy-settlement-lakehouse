-- Imbalance by region against curated Parquet / Athena-style catalog
SELECT
  region,
  COUNT(*) AS settlement_count,
  ROUND(SUM(kwh), 2) AS volume_kwh,
  ROUND(SUM(imbalance_gbp), 2) AS imbalance_gbp
FROM fact_settlements
GROUP BY region
ORDER BY imbalance_gbp DESC;
