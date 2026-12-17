{{ config(severity='warn') }}

select
    source_system,
    order_id,
    quantity
from {{ ref('fact_sales') }}
where quantity <= 0
