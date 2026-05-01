# U.S. Electricity Retail Price Analysis

An end-to-end data engineering and analytics project analyzing 25 years of U.S. 
retail electricity sales and pricing data sourced from the 
[EIA API](https://www.eia.gov/opendata/).

## Architecture
EIA REST API -> Databricks (Delta Table) -> dbt (Staging -> Intermediate -> Marts) -> Power BI + Python/Plotly

## Key Findings

- **Residential prices have nearly doubled since 2001** - a 97.77% increase, 
  outpacing commercial and industrial sectors significantly
- **Geography determines your bill** - Hawaii averages 30.53¢/kWh vs. North 
  Dakota at 6.97¢/kWh, nearly a 4x spread
- **The post-2020 price spike hit households hardest** - residential prices 
  diverged sharply from commercial and industrial after 2021
- **Transportation sector prices are rising rapidly** - consistent with EV 
  charging infrastructure buildout beginning around 2020

## Data Model

| Layer | Model | Description |
|-------|-------|-------------|
| Staging | `stg_eia_electricity_retail_sales` | Typed, cleaned, filtered source data |
| Intermediate | `int_retail_sales__national_monthly` | National aggregates by sector and month |
| Intermediate | `int_retail_sales__by_state` | State-level aggregates |
| Intermediate | `int_retail_sales__by_sector` | Sector mix at national level |
| Intermediate | `int_retail_sales__by_region` | Census division aggregates |
| Mart | `mart_price_trends` | Price trends for visualization |
| Mart | `mart_state_comparisons` | State comparison for map and ranking |
| Mart | `mart_sector_mix` | Sector share over time |
| Mart | `mart_region_comparisons` | Regional comparison |

## Visualizations

### Power BI Report
Five-page report covering:
- **Overview** National KPIs and headline price trend
- **Price Trends** Sector-level price history with event annotations
- **Regional Comparison** Census division price trends and rankings
- **State Rankings** Interactive map and bar chart with year slicer
- **Sector Mix** Sales volume and sector share over time
###### Versions
- Interactive version: `analyses/outputs/powerbi-eda.pbix`
- PDF version: `analyses/outputs/powerbi-eda.pdf`

### Python / Plotly
Interactive HTML charts in `analyses/outputs/python-eda.html`

## Data Source
[U.S. Energy Information Administration (EIA) Open Data API](https://www.eia.gov/opendata/)
- Electricity Retail Sales endpoint, monthly frequency, 2001 - 2026.

## Planned Enhancements
- Scikit-learn regression modeling on price drivers
- Time series forecasting (Prophet or ARIMA) on national price trends
- Automated pipeline refresh via Databricks Jobs