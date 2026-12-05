SELECT
    content_type,
    count(*) as items_published,
    avg(duration_seconds) as avg_runtime
from content_items
group by content_type
order by avg_runtime desc
