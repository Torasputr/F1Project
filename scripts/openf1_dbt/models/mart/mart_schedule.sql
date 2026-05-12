SELECT 
  m.meeting_key,
  meeting_name,
  meeting_official_name,
  session_key,
  session_type,
  session_name,
  country_key,
  country_code,
  country_name,
  location,
  country_flag,
  circuit_key,
  circuit_short_name,
  circuit_type,
  circuit_info_url,
  circuit_image,
  date_start,
  date_end,
  gmt_offset,
  year,
  is_cancelled
FROM {{ ref('dim_meetings') }} AS m
LEFT JOIN {{ ref('dim_sessions') }} AS s
ON m.meeting_key = s.meeting_key
