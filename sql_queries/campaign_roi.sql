-- Calculate cost-per-conversion (CPC) and ROI per campaign
SELECT 
    campaign,
    SUM(cost) AS total_cost,
    SUM(conversion) AS total_conversions,
    SUM(attribution) AS attributed_conversions,
    CASE WHEN SUM(conversion) > 0 THEN SUM(cost) / SUM(conversion) ELSE NULL END AS cost_per_conversion,
    CASE WHEN SUM(attribution) > 0 THEN SUM(cost) / SUM(attribution) ELSE NULL END AS cost_per_attributed_conversion
FROM criteo_impressions
GROUP BY campaign
ORDER BY cost_per_conversion ASC
LIMIT 20;
