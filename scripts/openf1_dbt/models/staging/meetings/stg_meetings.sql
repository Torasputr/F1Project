SELECT 
    CAST(meeting_key AS INT64) AS meeting_key,
    TRIM(CAST(meeting_name AS STRING)) AS meeting_name,
    TRIM(CAST(meeting_official_name AS STRING)) AS meeting_official_name,
    TRIM(CAST(location AS STRING)) AS location,
    CAST(country_key AS INT64) AS country_key,
    TRIM(CAST(country_code AS STRING)) AS country_code,
    TRIM(CAST(country_name AS STRING)) AS country_name,
    TRIM(CAST(country_flag AS STRING)) AS country_flag,
    CAST(circuit_key AS INT64) AS circuit_key,
    TRIM(CAST(circuit_short_name AS STRING)) AS circuit_short_name,
    TRIM(CAST(circuit_type AS STRING)) AS circuit_type,
    TRIM(CAST(circuit_info_url AS STRING)) AS circuit_info_url,
    TRIM(CAST(circuit_image AS STRING)) AS circuit_image,
    TRIM(CAST(gmt_offset AS STRING)) AS gmt_offset,
    SAFE_CAST(date_start AS TIMESTAMP) AS date_start,
    SAFE_CAST(date_end AS TIMESTAMP) AS date_end,
    CAST(year AS INT64) AS year,
    CAST(is_cancelled AS BOOLEAN) AS is_cancelled,
FROM {{ source('raw_openf1', 'meetings_raw')}}
qualify ROW_NUMBER() OVER (
    PARTITION BY meeting_key
    ORDER BY SAFE_CAST(date_start AS TIMESTAMP) DESC
) = 1