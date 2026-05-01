with base as (
    select * from {{ ref('stg_eia_electricity_retail_sales')}}
    where state_short != 'US' and geo_type = 'region'
),

final as (
    select
        period_date,
        period_year,
        period_month,
        state_short,
        state_name,
        avg(cents_per_kwh)                              as avg_cents_per_kwh,
        sum(revenue_millions)                           as total_revenue_millions,
        sum(sales_million_kwh)                          as total_sales_million_kwh,
        sum(number_of_customers)                        as total_customers
    from base
    group by period_date, period_year, period_month, state_short, state_name
)

select * from final