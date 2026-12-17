with source_total as (
    select sum(quantity * unit_price * (1 - discount)) as amount
    from (
      select quantity, unit_price, discount
      from {{ source('raw', 'order_details') }}
      union all
      select quantity, unit_price, discount
      from {{ source('raw', 'legacy_order_details') }}
    ) as raw_order_details
),
fact_total as (
    select sum(net_amount) as amount
    from {{ ref('fact_sales') }}
)

select
    source_total.amount as source_amount,
    fact_total.amount as fact_amount
from source_total
cross join fact_total
where round(source_total.amount, 2)
    is distinct from round(fact_total.amount, 2)