select
    user_id,
    product_id,
    sum(total_amount) as total_revenue
from transactions
group by user_id, product_id
having quantity >= 2
order by user_id, total_revenue DESC
