CREATE OR REPLACE VIEW forecasting_features AS

SELECT

    o.sales_date,

    o.store_id,

    s.store_name,

    s.city,

    c.day_of_week,

    c.weekend_flag,

    c.bank_holiday,

    w.weather_condition,

    ROUND(AVG(w.max_temperature),2) AS avg_temperature,

    ROUND(AVG(w.rainfall_mm),2) AS avg_rainfall,

    COUNT(DISTINCT o.order_id) AS total_orders,

    SUM(st.quantity) AS total_items_sold,

    ROUND(
        SUM(
            (st.selling_price * st.quantity)
            - st.discount_amount
        ),
        2
    ) AS revenue,
	CASE
    WHEN COUNT(st.promotion_id) > 0 THEN TRUE
    ELSE FALSE
END AS promotion_active

FROM orders o

JOIN sales_transactions st
ON o.order_id = st.order_id

JOIN stores s
ON o.store_id = s.store_id

JOIN calendar c
ON o.sales_date = c.calendar_date

JOIN weather w
ON w.weather_date = o.sales_date
AND w.city = s.city

WHERE st.refund_flag = FALSE

GROUP BY

    o.sales_date,

    o.store_id,

    s.store_name,

    s.city,

    c.day_of_week,

    c.weekend_flag,

    c.bank_holiday,

    w.weather_condition

ORDER BY

    o.sales_date,

    o.store_id;

SELECT *
FROM forecasting_features
LIMIT 10;

SELECT current_user;

ALTER USER postgres
WITH PASSWORD 'admin';