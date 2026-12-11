select
    campaign,
    sum(opened) as open_count
from push_notifs
where opened = 'true' and campaign is not null
group by campaign
order by open_count desc, campaign
