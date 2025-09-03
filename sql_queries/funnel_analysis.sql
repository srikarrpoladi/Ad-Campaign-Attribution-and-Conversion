-- Funnel: first click, conversion, attributed conversion
SELECT 
    campaign,
    COUNT(DISTINCT uid) AS users_seen,
    SUM(click) AS total_clicks,
    SUM(conversion) AS total_conversions,
    SUM(attribution) AS total_attributions,
    AVG(cost) AS avg_cost_per_impression
FROM criteo_impressions
GROUP BY campaign
ORDER BY total_conversions DESC;
