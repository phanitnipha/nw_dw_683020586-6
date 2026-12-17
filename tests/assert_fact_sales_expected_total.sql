with fact_total as (
    select sum(net_amount) as amount
    from {{ ref('fact_sales') }}
)

select amount
from fact_total
where round(coalesce(amount, 0), 2) <> 942697.65
