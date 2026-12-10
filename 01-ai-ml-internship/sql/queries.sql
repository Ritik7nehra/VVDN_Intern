-- Analytical SQL on the CCPP data (SQLite dialect; BigQuery equivalents noted per query).
-- Tables created by run_sql.py:
--   readings(id, AT, V, AP, RH, PE)             all 9,568 rows
--   test_predictions(id, pred_PE)               champion-model predictions for the held-out 20%

-- name: temperature_bands
-- Output and humidity by ambient-temperature band. (BigQuery: identical; use APPROX_QUANTILES for percentiles.)
SELECT CASE WHEN AT < 10 THEN '1) <10C'
            WHEN AT < 20 THEN '2) 10-20C'
            WHEN AT < 30 THEN '3) 20-30C'
            ELSE '4) 30C+' END AS band,
       COUNT(*)              AS n,
       ROUND(AVG(PE), 1)     AS avg_pe_mw,
       ROUND(AVG(RH), 1)     AS avg_rh,
       ROUND(MIN(PE), 1)     AS min_pe,
       ROUND(MAX(PE), 1)     AS max_pe
FROM readings
GROUP BY band
ORDER BY band;

-- name: quartile_sensitivity
-- NTILE window: how much does output fall from the coolest to the hottest quartile?
-- (BigQuery: NTILE(4) OVER (ORDER BY AT) works unchanged.)
WITH q AS (SELECT PE, AT, NTILE(4) OVER (ORDER BY AT) AS quartile FROM readings)
SELECT quartile, ROUND(MIN(AT), 1) AS at_min, ROUND(MAX(AT), 1) AS at_max, ROUND(AVG(PE), 1) AS avg_pe_mw
FROM q GROUP BY quartile ORDER BY quartile;

-- name: duplicate_readings
-- Data-quality check: identical sensor readings appearing more than once.
SELECT AT, V, AP, RH, PE, COUNT(*) AS copies
FROM readings
GROUP BY AT, V, AP, RH, PE
HAVING COUNT(*) > 1
ORDER BY copies DESC, AT
LIMIT 5;

-- name: duplicate_summary
SELECT COUNT(*) AS duplicated_groups, SUM(copies - 1) AS surplus_rows
FROM (SELECT COUNT(*) AS copies FROM readings GROUP BY AT, V, AP, RH, PE HAVING COUNT(*) > 1);

-- name: humidity_over_100
-- Data-quality check: physically implausible relative humidity.
SELECT COUNT(*) AS rows_over_100, ROUND(MAX(RH), 2) AS max_rh FROM readings WHERE RH > 100;

-- name: zscore_outliers
-- Rows more than 3 standard deviations from the mean on PE, via window aggregates.
-- (BigQuery: replace the manual SQRT(...) with STDDEV(PE) OVER ().)
WITH s AS (
  SELECT id, PE,
         AVG(PE) OVER () AS mu,
         SQRT(AVG(PE * PE) OVER () - AVG(PE) OVER () * AVG(PE) OVER ()) AS sd
  FROM readings)
SELECT COUNT(*) AS rows_beyond_3_sd FROM s WHERE ABS(PE - mu) > 3 * sd;

-- name: correlation_with_output
-- Pearson correlation with PE computed in SQL. (BigQuery: CORR(x, PE).)
SELECT 'AT' AS feature, ROUND((AVG(AT*PE) - AVG(AT)*AVG(PE)) / SQRT((AVG(AT*AT)-AVG(AT)*AVG(AT)) * (AVG(PE*PE)-AVG(PE)*AVG(PE))), 3) AS corr FROM readings
UNION ALL SELECT 'V',  ROUND((AVG(V*PE)  - AVG(V)*AVG(PE))  / SQRT((AVG(V*V)-AVG(V)*AVG(V))   * (AVG(PE*PE)-AVG(PE)*AVG(PE))), 3) FROM readings
UNION ALL SELECT 'AP', ROUND((AVG(AP*PE) - AVG(AP)*AVG(PE)) / SQRT((AVG(AP*AP)-AVG(AP)*AVG(AP)) * (AVG(PE*PE)-AVG(PE)*AVG(PE))), 3) FROM readings
UNION ALL SELECT 'RH', ROUND((AVG(RH*PE) - AVG(RH)*AVG(PE)) / SQRT((AVG(RH*RH)-AVG(RH)*AVG(RH)) * (AVG(PE*PE)-AVG(PE)*AVG(PE))), 3) FROM readings;

-- name: error_by_band
-- Model monitoring query: where is the champion model weakest? Joins predictions back to readings.
SELECT CASE WHEN r.AT < 10 THEN '1) <10C' WHEN r.AT < 20 THEN '2) 10-20C' WHEN r.AT < 30 THEN '3) 20-30C' ELSE '4) 30C+' END AS band,
       COUNT(*) AS n,
       ROUND(AVG(ABS(p.pred_PE - r.PE)), 2) AS mae_mw,
       ROUND(AVG(p.pred_PE - r.PE), 2)      AS mean_error_mw
FROM readings r JOIN test_predictions p USING (id)
GROUP BY band ORDER BY band;

-- name: worst_predictions
SELECT r.id, ROUND(r.AT,1) AS at, ROUND(r.RH,1) AS rh, ROUND(r.PE,1) AS actual, ROUND(p.pred_PE,1) AS predicted,
       ROUND(ABS(p.pred_PE - r.PE),1) AS abs_error
FROM readings r JOIN test_predictions p USING (id)
ORDER BY abs_error DESC LIMIT 5;
