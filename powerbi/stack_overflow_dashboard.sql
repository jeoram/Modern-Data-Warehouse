SELECT
    country,
    respondent_count,
    developer_count
FROM analytics.survey_summary
ORDER BY respondent_count DESC;
