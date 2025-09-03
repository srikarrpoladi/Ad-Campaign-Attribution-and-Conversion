-- Get all user click paths in order of timestamp
SELECT 
    uid,
    campaign,
    timestamp,
    click,
    conversion,
    attribution,
    ROW_NUMBER() OVER(PARTITION BY uid ORDER BY timestamp) AS step
FROM criteo_impressions
WHERE click = 1 OR conversion = 1
ORDER BY uid, timestamp;
