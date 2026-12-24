select
    category,
    count(*) as product_count,
    avg(rating) as avg_rating,
    avg(price) as avg_price
from products
where rating >= 3
group by category
having count(*) > 8 
order by avg_rating desc
