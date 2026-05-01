select * from {{ ref('int_retail_sales__by_sector')}}
order by period_date, sector_name