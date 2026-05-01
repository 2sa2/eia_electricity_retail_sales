select * from {{ ref('int_retail_sales__national_monthly') }}
order by period_date, sector_name