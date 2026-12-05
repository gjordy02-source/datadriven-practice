select
    lower(author) as author,
    count(distinct lower(env_name)) as env_count
from deploy_logs
where lower(env_name) in ('dev', 'staging', 'production')
group by lower(author)
having count(distinct lower(env_name)) >= 2
