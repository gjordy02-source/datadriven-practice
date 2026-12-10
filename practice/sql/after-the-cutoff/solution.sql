select
    svc_name,
    count(*) as deploy_count,
    cast(max(dur_secs)as float)/60 as max_duration_min
from deploy_logs
where env_name = 'production'
and strftime('%m', deploy_at) >= '04'
group by svc_name
order by deploy_count desc
