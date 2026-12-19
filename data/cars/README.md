# Car sales sample project: data files

| File | What it is |
|---|---|
| sources/Car Sales Data.xlsx | The original main file, unchanged (23,906 sales, 2020-2021). Probably the Kaggle "Car Sales Report" dataset, which looks synthetic. |
| car_sales.csv | The main file after light cleanup: column names fixed, Engine encoding fixed, Phone dropped, Year and Month added. |
| cities.csv | Supporting file: 7 branch cities with economic indicators. Key: Dealer_Region. |
| brands.csv | Brand lookup: origin country, Luxury/Mainstream segment, and whether the brand was still active in 2021. Key: Company. |
| car_sales.db | SQLite database with the three tables above. |
| car_sales_project.xlsx | The three tables as sheets of one Excel workbook. |

## Source of cities.csv
U.S. Census Bureau, American Community Survey 5-year estimates 2020-2024 (release acs2024_5yr), Place level.
Retrieved 2026-12-17 through the Census Reporter API (api.censusreporter.org/1.0/data/show/latest).
Tables: B01003 (population), B01002 (median age), B19013 (median household income), B19301 (per capita income),
B17001 (poverty), B23025 (unemployment), B15003 (bachelor's or higher), B25077 (median home value),
B25044 (households with no vehicle), B08301 (means of transportation to work).
Cities were identified from the dealer ZIP codes in the main file (Dealer_No).
