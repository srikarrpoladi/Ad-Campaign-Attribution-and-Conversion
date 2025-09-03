-- Compare conversion rates between two campaigns (A and B)
WITH ab AS (
    SELECT 
        campaign,
        COUNT(DISTINCT uid) AS users,
        SUM(conversion) AS conversions,
        CAST(SUM(conversion) AS FLOAT)/COUNT(DISTINCT uid) AS conversion_rate
    FROM criteo_impressions
    WHERE campaign IN ('CAMPAIGN_A', 'CAMPAIGN_B')
    GROUP BY campaign
)
SELECT * FROM ab;
