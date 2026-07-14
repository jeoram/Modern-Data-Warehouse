SELECT
    country,
    COUNT(*) AS respondent_count,
    COUNT(CASE WHEN main_branch ILIKE '%developer%' THEN 1 END) AS developer_count,
    COUNT(CASE WHEN age ILIKE '%18%' THEN 1 END) AS under_18_count,
    COUNT(CASE WHEN employment ILIKE '%full%' THEN 1 END) AS full_time_count,
    COUNT(CASE WHEN remote_work ILIKE '%hybrid%' OR remote_work ILIKE '%remote%' THEN 1 END) AS remote_friendly_count
FROM {{ source('raw', 'stackoverflow_survey') }}
GROUP BY country
ORDER BY respondent_count DESC
