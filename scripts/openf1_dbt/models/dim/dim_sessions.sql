SELECT 
    session_key,
    session_type,
    session_name,
    date_start,
    date_end,
    meeting_key,
    is_cancelled
FROM {{ ref('stg_sessions')}}