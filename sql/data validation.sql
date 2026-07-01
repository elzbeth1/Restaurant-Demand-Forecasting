-- Row Count Validation
SELECT 'products' AS table_name, COUNT(*) AS row_count FROM products
UNION ALL
SELECT 'stores', COUNT(*) FROM stores
UNION ALL
SELECT 'calendar', COUNT(*) FROM calendar
UNION ALL
SELECT 'weather', COUNT(*) FROM weather
UNION ALL
SELECT 'promotions', COUNT(*) FROM promotions
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'sales_transactions', COUNT(*) FROM sales_transactions;

--Null values validation

-- products

SELECT *
FROM products
WHERE product_id IS NULL
   OR product_name IS NULL
   OR category IS NULL
   OR selling_price IS NULL;

-- Stores
SELECT *
FROM stores
WHERE store_id IS NULL
   OR store_name IS NULL
   OR city IS NULL;

-- Calendar
SELECT *
FROM calendar
WHERE calendar_date IS NULL;

--Weather

SELECT *
FROM weather
WHERE weather_date IS NULL
   OR city IS NULL
   OR weather_condition IS NULL;

-- Promotions

SELECT *
FROM promotions
WHERE promotion_id IS NULL;

--Orders
SELECT *
FROM orders
WHERE order_id IS NULL
   OR store_id IS NULL
   OR order_timestamp IS NULL;

--Sales Transactions
SELECT *
FROM sales_transactions
WHERE transaction_id IS NULL
   OR order_id IS NULL
   OR product_id IS NULL
   OR store_id IS NULL;

--Duplicate Validation
--Products

select product_id,count(product_id)
from products
group by product_id
having count(product_id)>1

--Stores
SELECT store_id, COUNT(*)
FROM stores
GROUP BY store_id
HAVING COUNT(*) > 1;

--Orders
SELECT order_id, COUNT(*)
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;

--Transactions
SELECT transaction_id, COUNT(*)
FROM sales_transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1;

--Date Range Validation
SELECT
MIN(order_timestamp),
MAX(order_timestamp)
FROM orders;

-- Basic Business Validation

-- Payment Method Distribution

select payment_method,count(*),
round(100.0*count(*)/sum(count(*)) over(),2) as percentage
from sales_transactions
group by payment_method

--Refund Distribution
select refund_flag,count(*) as transactions,
round(100.0*count(*)/sum(count(*)) over(),2) as percentage
from sales_transactions
group by refund_flag

