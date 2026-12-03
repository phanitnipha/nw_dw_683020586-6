with known_shippers as (
    select
        row_number() over (order by shipper_id) as shipper_key,
        shipper_id,
        shipper_company,
        city,
        state_province,
        country_region,
        current_timestamp as insertion_timestamp
    from {{ ref('stg_shippers') }}
)

select
    shipper_key,
    shipper_id,
    shipper_company,
    city,
    state_province,
    country_region,
    insertion_timestamp
from known_shippers

union all

select
    0 as shipper_key,
    cast(null as integer) as shipper_id,
    'Unknown' as shipper_company,
    cast(null as varchar) as city,
    cast(null as varchar) as state_province,
    cast(null as varchar) as country_region,
    current_timestamp as insertion_timestamp