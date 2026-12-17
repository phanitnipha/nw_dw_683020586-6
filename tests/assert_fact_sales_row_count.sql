with fact_count as (
    select count(*) as row_count
    from {{ ref('fact_sales') }}
)

select row_count
from fact_count
where row_count <> 2213
