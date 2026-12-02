select
    id      as shippers_id,
    company as shippers_company,
    city,
    state_province,
    country_region
from {{ source('raw', 'shippers') }}