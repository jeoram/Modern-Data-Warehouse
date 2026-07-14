SELECT
    country,
    COUNT(*) AS respondent_count,
    COUNT(CASE WHEN main_branch ILIKE '%developer%' THEN 1 END) AS developer_count,
    COUNT(CASE WHEN age ILIKE '%18%' THEN 1 END) AS under_18_count
FROM {{ source('raw', 'stackoverflow_survey') }}
GROUP BY country
ORDER BY respondent_count DESC
