select
    i.content_type,
    count(*) as view_count
from content_views v
inner join content_items i
on v.content_id = i.content_id
group by content_type
