-- Section 1 — Revenue Analysis

--Total Revenue
-- excluding refunded transactions because it doesnt contribute to revenue
select round(sum((quantity*selling_price)-discount_amount),2) as total_revenue
from sales_transactions
where refund_flag = FALSE



--Total Orders
--How many customers did we serve?
select count(*) as total_orders
from orders

-- Total Quantity Sold
--How many items did we sell?
select sum(quantity) total_quantity
from sales_transactions
where refund_flag=False

--Average Order Value
--What's the average spend per customer?

select round(avg(order_total),2) as average_order_value
from
(select order_id, round(sum((quantity*selling_price)-discount_amount),2) as order_total
from sales_transactions
where refund_flag=False
group by order_id) t


--Section 2 — Product Performance
select p.product_name,p.category, sum(quantity) as total_qty_sold
from sales_transactions s 
join products p
on s.product_id=p.product_id
where s.refund_flag=False
group by p.product_name,p.category
order by total_qty_sold desc

--Highest Revenue Products
-- Sometimes the best-selling item isn't the one making the most money.
select p.product_name,p.category,round(sum((s.quantity*s.selling_price)-s.discount_amount),2) as total_revenue
from sales_transactions s 
join products p
on s.product_id=p.product_id
where s.refund_flag=False
group by p.product_name,p.category
order by total_revenue desc 

-- Rank Products by Revenue
select p.product_name,p.category,
round(sum((s.quantity*s.selling_price)-s.discount_amount),2) as total_revenue,
rank() over(order by round(sum((s.quantity*s.selling_price)-s.discount_amount),2) desc) as revenue_rank
from sales_transactions s 
join products p
on s.product_id=p.product_id
where s.refund_flag=False
group by p.product_name,p.category
order by total_revenue desc 

--What percentage of total revenue does each category contribute?
with category_revenue as (
select p.category,round(sum((s.quantity*s.selling_price)-s.discount_amount),2) as total_revenue
from sales_transactions s
join products p
on s.product_id=p.product_id
group by p.category
)
select category,total_revenue, 
round(100*total_revenue/sum(total_revenue) over()) as percentage_revenue
from category_revenue
order by percentage_revenue desc

-- Section 3 — Store Performance
--Revenue by Store

select t.store_id,s.store_name, round(sum((t.quantity*t.selling_price)-t.discount_amount),2) as  store_revenue
from sales_transactions t 
join stores s
on t.store_id=s.store_id
group by t.store_id,s.store_name
order by store_revenue desc

/*
Orders by Store

Business Question: Which store serves the most customers?
*/
select o.store_id,s.store_name,count(*) as total_no_of_orders
from orders o
join stores s
on o.store_id=s.store_id
group by o.store_id,s.store_name
order by total_no_of_orders desc

/*
Average Order Value by Store

This is a KPI restaurant managers monitor constantly.
*/

SELECT
    store_name,
    city,
    ROUND(AVG(order_total),2) AS average_order_value

FROM (

    SELECT

        o.order_id,

        s.store_name,

        s.city,

        SUM(
            (st.selling_price * st.quantity)
            - st.discount_amount
        ) AS order_total

    FROM orders o

    JOIN sales_transactions st

        ON o.order_id = st.order_id

    JOIN stores s

        ON o.store_id = s.store_id

    WHERE st.refund_flag = FALSE

    GROUP BY

        o.order_id,

        s.store_name,

        s.city

) t

GROUP BY

    store_name,

    city

ORDER BY average_order_value DESC;

--CTE Version

WITH order_totals AS (

    SELECT
        o.order_id,
        s.store_name,
        s.city,
        SUM(
            (st.selling_price * st.quantity)
            - st.discount_amount
        ) AS order_total

    FROM orders o
    JOIN sales_transactions st
        ON o.order_id = st.order_id
    JOIN stores s
        ON o.store_id = s.store_id

    WHERE st.refund_flag = FALSE

    GROUP BY
        o.order_id,
        s.store_name,
        s.city
)

SELECT
    store_name,
    city,
    ROUND(AVG(order_total), 2) AS average_order_value
FROM order_totals
GROUP BY
    store_name,
    city
ORDER BY average_order_value DESC;

--Revenue Contribution by Store
with rev_by_store as (
select s.city,s.store_name,sum((quantity*selling_price)-discount_amount) as total_revenue
from sales_transactions st
join stores s
on st.store_id=s.store_id
where refund_flag=False
group by s.city,s.store_name
)
select city,store_name,total_revenue, 
round(100.0*total_revenue/sum(total_revenue) over(),2) as rev_percentage
from rev_by_store
order by total_revenue desc

-- Rank Stores by Revenue
select s.store_name,round(sum((quantity*selling_price)-discount_amount),2) as total_revenue,
rank() over(order by sum((quantity*selling_price)-discount_amount) desc) as store_rank
from sales_transactions st
join stores s
on st.store_id=s.store_id
where refund_flag=False
group by s.store_name

--Compare Each Store Against Company Average

WITH store_revenue AS (

SELECT

    s.store_name,

    SUM(
        (st.selling_price * st.quantity)
        - st.discount_amount
    ) AS revenue

FROM sales_transactions st

JOIN stores s

ON st.store_id = s.store_id

WHERE refund_flag = FALSE

GROUP BY s.store_name

)

SELECT

store_name,

ROUND(revenue,2) AS revenue,

ROUND(

AVG(revenue) OVER(),

2

) AS company_average,

ROUND(

revenue

-

AVG(revenue) OVER(),

2

) AS difference_from_average

FROM store_revenue

ORDER BY revenue DESC;

--Section 4 — Time Series Analysis

/*
Daily Revenue Trend

Business Question: How does revenue change day by day? */

select 
order_date,
round(sum((quantity*selling_price)-discount_amount),2) as daily_revenue
from sales_transactions
where refund_flag=False
group by order_date

/* Daily Orders

Business Question: How many customer orders do we receive each day? */
select order_date, count(*) as total_orders
from sales_transactions
where refund_flag=False
group by order_date

-- Day of Week Analysis
select c.day_of_week, count(distinct st.order_id) as total_orders, 
round(sum(st.quantity*st.selling_price-st.discount_amount),2) as revenue
from sales_transactions st
join calendar c
on st.order_date=c.calendar_date
where st.refund_flag=False
group by c.day_of_week
order by 
CASE
 when c.day_of_week='Monday' then 1
 when c.day_of_week='Tuesday' then 2
 when c.day_of_week='Wdenesday' then 3
 when c.day_of_week='Thursday' then 4
 when c.day_of_week='Friday' then 5
 when c.day_of_week='Saturday' then 6
 when c.day_of_week='Sunday' then 7
End

-- Weekend vs Weekday

select 
case
when c.weekend_flag=True then 'Weekend'
else 'Weekday'
end as day_type,
count(distinct st.order_id),round(sum((st.quantity*st.selling_price)-st.discount_amount),2) as revenue
from calendar c
join sales_transactions st
on c.calendar_date=st.order_date
where st.refund_flag=False
group by c.weekend_flag

--monthy revenue
select c.month, round(sum((st.quantity*st.selling_price)-st.discount_amount),2) as monthly_revenue
from calendar c
join sales_transactions st
on c.calendar_date=st.order_date
where st.refund_flag=False
group by c.month

--Hourly demand
select extract(hour from order_timestamp)as hours,count(*) total_orders
from orders o

group by hours
order by hours

--7-Day Moving Average (Window Function)
/*
Why is this useful?

This smooths out daily fluctuations and lets managers see the underlying trend. 
It's also an excellent bridge into forecasting because moving averages are a 
common time-series concept.
*/
WITH daily_revenue AS (

SELECT

    order_date,

    SUM(
        (selling_price * quantity)
        - discount_amount
    ) AS revenue

FROM sales_transactions

WHERE refund_flag = FALSE

GROUP BY order_date

)

SELECT

order_date,

ROUND(revenue,2) AS revenue,

ROUND(

AVG(revenue) OVER(

ORDER BY order_date

ROWS BETWEEN 6 PRECEDING AND CURRENT ROW

),

2

) AS seven_day_moving_average

FROM daily_revenue

ORDER BY order_date;

--Running Revenue (Cumulative Revenue)
select order_date,round(sum((quantity*selling_price)-discount_amount),2) daily_revenue,
round(sum(sum((quantity*selling_price)-discount_amount))  over(order by order_date),2) cumulative_rvenue
from sales_transactions
where refund_flag=False
group by order_date
order by order_date

-- using CTE
with daily_revenue as(
select  order_date,round(sum((quantity*selling_price)-discount_amount),2) daily_revenue
from sales_transactions
where refund_flag=False
group by order_date
order by order_date
)
select order_date,daily_revenue,sum(daily_revenue) over(order by order_date) cum_revenue
from daily_revenue















SELECT

    order_date,

    ROUND(

        SUM(
            (selling_price * quantity)
            - discount_amount
        ),

        2

    ) AS daily_revenue,

    ROUND(

        SUM(

            SUM(
                (selling_price * quantity)
                - discount_amount
            )

        ) OVER(

            ORDER BY order_date

        ),

        2

    ) AS cumulative_revenue

FROM sales_transactions

WHERE refund_flag = FALSE

GROUP BY order_date

ORDER BY order_date;

--Promotion Analysis
select coalesce(p.promotion_name,'No Promotion') Promotion,
round(sum((quantity*selling_price)-discount_amount),2) revenue
from sales_transactions st
left join promotions p
on st.promotion_id=p.promotion_id
where refund_flag=False
group by COALESCE(p.promotion_name, 'No Promotion')
order by revenue desc

/*
Total Discount Given

How much money did promotions cost the business?
*/

select  COALESCE(p.promotion_name, 'No Promotion') AS promotion,round(sum(st.discount_amount),2) total_discount
from sales_transactions st
left join promotions p
on st.promotion_id=p.promotion_id
where refund_flag=False
group by COALESCE(p.promotion_name, 'No Promotion')
order by total_discount desc

--Promotion Usage
SELECT
    COALESCE(p.promotion_name, 'No Promotion') AS promotion,
    COUNT(*) AS transactions
FROM sales_transactions st
LEFT JOIN promotions p
    ON st.promotion_id = p.promotion_id
GROUP BY COALESCE(p.promotion_name, 'No Promotion')
ORDER BY transactions DESC;

-- Average Discount Per Transaction
SELECT
    COALESCE(p.promotion_name, 'No Promotion') AS promotion,
    ROUND(
        AVG(st.discount_amount),
        2
    ) AS average_discount
FROM sales_transactions st
LEFT JOIN promotions p
    ON st.promotion_id = p.promotion_id
GROUP BY COALESCE(p.promotion_name, 'No Promotion')
ORDER BY average_discount DESC;

-- Weather Analysis
--Revenue by Weather
select w.weather_condition,round(sum((quantity*selling_price)-discount_amount),2) revenue
from sales_transactions st
join stores s
on st.store_id=s.store_id
join weather w
ON st.order_date = w.weather_date
   AND s.city = w.city
where st.refund_flag=False
group by w.weather_condition
order by revenue desc

--Orders by weather
select weather_condition,count(distinct order_id) total_orders
from sales_transactions st
join stores s
on st.store_id=s.store_id
join weather w
on st.order_date=w.weather_date and s.city=w.city
group by weather_condition
order by total_orders desc

