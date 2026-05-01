with source as (
    select * from {{ source('eia', 'eia_electricity_retail_sales')}}
),

renamed as (
    select
        customers                                                       as number_of_customers,
        to_date(period, 'yyyy-MM')                                      as period_date,
        year(to_date(period, 'yyyy-MM'))                                as period_year,
        month(to_date(period, 'yyyy-MM'))                               as period_month,
        cast(price as double)                                           as cents_per_kwh,
        cast(revenue as double)                                         as revenue_millions,
        cast(sales as double)                                           as sales_million_kwh,
        concat(
            upper(substring(sectorName, 1, 1)),
            lower(substring(sectorName, 2, length(sectorName)))
        )                                                               as sector_name,
        sectorid                                                        as sector_id,
        stateDescription                                                as state_name,
        stateid                                                         as state_short,
        case
            when stateDescription in (
                'East North Central', 'East South Central', 'Middle Atlantic',
                'Mountain', 'New England', 'Pacific Contiguous', 'Pacific Noncontiguous',
            'South Atlantic', 'West North Central', 'West South Central'
        ) then 'region'
        else 'state'
        end as geo_type
    from source
    where lower(sectorName) != 'other'
        and not (lower(sectorName) = 'transportation' and to_date(period, 'yyyy-MM') <= '2002-12-01')
)

select * from renamed