-- Q3: ยอดขายของแต่ละหมวดสินค้า รายปี
select
    p.category,
    d.year,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales as f
join main_warehouse.dim_product as p using (product_key)
join main_warehouse.dim_date as d
    on d.date_key = f.order_date_key
group by
    p.category,
    d.year
order by
    p.category,
    d.year;