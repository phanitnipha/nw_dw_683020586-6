select
id        as employee_id,
company   as employee_company,
city,
state_province,
country_region
from {{ source('raw', 'employees')}}