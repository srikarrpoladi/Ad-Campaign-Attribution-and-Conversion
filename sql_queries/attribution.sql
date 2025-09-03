-- First-click attribution
WITH first_click AS (
    SELECT 
        uid,
        MIN(timestamp) AS first_click_time
    FROM criteo_impressions
    WHERE click = 1
    GROUP BY uid
)
SELECT 
    c.campaign,
    COUNT(DISTINCT i.uid) AS conversions_first_click
FROM criteo_impressions i
JOIN first_click f ON i.uid = f.uid AND i.timestamp = f.first_click_time
JOIN criteo_impressions c ON c.uid = i.uid
WHERE i.conversion = 1
GROUP BY c.campaign
ORDER BY conversions_first_click DESC;
