select distinct order_id, customer_id, city, order_date, amount from {{ source('bronze','orders') }}
