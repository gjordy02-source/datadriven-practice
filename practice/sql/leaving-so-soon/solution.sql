SELECT
    user_id,
    avg(session_duration_sec) as avg_duration
from user_sessions
group by user_id
having avg(session_duration_sec) < 1000
