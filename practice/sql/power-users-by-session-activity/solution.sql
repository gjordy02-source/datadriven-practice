select
    us.user_id,
    us.username,
    count(*) as session_count,
    sum(pages_viewed) as total_pages
from users as us
join user_sessions as uss
on us.user_id = uss.user_id
where us.account_status = 'active'
group by us.user_id
having sum(pages_viewed) / count(*) >= 25 and count(*) >=3
order by total_pages desc
