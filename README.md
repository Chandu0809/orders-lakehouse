# Orders Lakehouse (Databricks + dbt + Power BI)

Medallion pipeline on **synthetic** food-delivery data.

Bronze (Delta tables) -> Silver (dbt staging) -> Gold (dbt marts) -> Power BI

## Run it
1. Import `notebooks/01_load_bronze.py` into Databricks Free Edition and run it.
2. `pip install dbt-databricks`
3. Copy `profiles.example.yml` to `~/.dbt/profiles.yml` and set the three environment variables.
4. `dbt build`
5. In Power BI, connect to Databricks and load `workspace.orders.mart_daily_sales`.
