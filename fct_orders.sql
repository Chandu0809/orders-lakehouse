select
    o.order_id, o.customer_id, o.city, o.order_date, o.amount,
    p.payment_status, d.delivery_minutes,
    d.delivery_minutes <= 40 as is_on_time
from {{ ref('stg_orders') }} o
left join {{ ref('stg_payments') }} p on o.order_id = p.order_id
left join {{ ref('stg_deliveries') }} d on o.order_id = d.order_id
