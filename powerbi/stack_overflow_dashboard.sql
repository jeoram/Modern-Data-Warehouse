SELECT
    country,
    respondent_count,
    developer_count,
    full_time_count,
    remote_friendly_count,
    under_18_count
FROM analytics.survey_summary
WHERE country IS NOT NULL
ORDER BY respondent_count DESC;
