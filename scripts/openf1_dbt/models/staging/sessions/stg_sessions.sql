SELECT 
    CAST(session_key AS INT) AS session_key,
    TRIM(CAST(session_type AS STRING)) as session_type,
    TRIM(CAST(session_name AS STRING)) as session_name,
    CAST(date_start AS TIMESTAMP) as date_start,
    CAST(date_end AS TIMESTAMP) as date_end,
    CAST(meeting_key AS INT) as meeting_key,
    CAST(circuit_key AS INT) as circuit_key,
    TRIM(CAST(circuit_short_name AS STRING)) as circuit_short_name, 
    CAST(country_key AS INT) as country_key,
    TRIM(CAST(country_code AS STRING)) as country_code,
    TRIM(CAST(country_name AS STRING)) as country_name,
    TRIM(CAST(location AS STRING)) as location,
    CAST(gmt_offset AS STRING) as gmt_offset,
    CAST(year AS INT) as year,
    CAST(is_cancelled AS BOOLEAN) as is_cancelled
FROM {{ source('raw_openf1', 'sessions_raw') }}