select * from {{ ref('int_retail_sales__by_state')}}
order by period_date, state_short