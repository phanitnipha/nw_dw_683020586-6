select
    c.company,
    c.city,
    count(distinct f.order_id) as orders,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_customer c using (customer_key)
group by 1, 2
order by revenue desc
limit 5