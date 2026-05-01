select * from {{ ref('int_retail_sales__by_region')}}
order by period_date, state_short