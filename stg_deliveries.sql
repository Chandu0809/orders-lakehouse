select order_id, delivery_minutes from {{ source('bronze','deliveries') }}
