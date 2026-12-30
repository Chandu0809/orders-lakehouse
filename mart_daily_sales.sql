select
    order_date, city,
    count(*) as orders,
    sum(case when payment_status = 'SUCCESS' then amount else 0 end) as revenue,
    avg(case when is_on_time then 1.0 else 0.0 end) as on_time_rate
from {{ ref('fct_orders') }}
group by order_date, city
