select order_id, payment_status from {{ source('bronze','payments') }}
