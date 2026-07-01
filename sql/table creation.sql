DROP TABLE IF EXISTS sales_transactions CASCADE;
DROP TABLE IF EXISTS weather CASCADE;
DROP TABLE IF EXISTS calendar CASCADE;
DROP TABLE IF EXISTS promotions CASCADE;
DROP TABLE IF EXISTS bom CASCADE;
DROP TABLE IF EXISTS stores CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS orders CASCADE;

--products

CREATE TABLE products (

    product_id VARCHAR(10) PRIMARY KEY,

    product_name VARCHAR(100) NOT NULL,

    category VARCHAR(30) NOT NULL,

    meal_period VARCHAR(30) NOT NULL,

    selling_price DECIMAL(8,2) NOT NULL,

    cost_price DECIMAL(8,2) NOT NULL,

    recipe_id VARCHAR(10),

    popularity_score INT,

    active_flag BOOLEAN

);

--Stores

CREATE TABLE stores (

    store_id VARCHAR(10) PRIMARY KEY,

    store_name VARCHAR(100) NOT NULL,

    city VARCHAR(50) NOT NULL,

    region VARCHAR(50),

    seating_capacity INT,

    base_customers INT,

    opening_date DATE,

    active_flag BOOLEAN

);

--Calendar

CREATE TABLE calendar (

    calendar_date DATE PRIMARY KEY,

    day_of_week VARCHAR(15),

    month INT,

    quarter INT,

    weekend_flag BOOLEAN,

    bank_holiday BOOLEAN

);

--Weather
CREATE TABLE weather (

    weather_date DATE,

    city VARCHAR(50),

    max_temperature DECIMAL(5,2),

    rainfall_mm DECIMAL(5,2),

    weather_condition VARCHAR(30),

    PRIMARY KEY (weather_date, city)

);

-- promotions
CREATE TABLE promotions (

    promotion_id VARCHAR(10) PRIMARY KEY,

    promotion_name VARCHAR(100),

    applicable_category VARCHAR(30),

    discount_percentage DECIMAL(5,2),

    start_date DATE,

    end_date DATE

);

-- sales transactions

CREATE TABLE sales_transactions (

    transaction_id INT PRIMARY KEY,

    order_id VARCHAR(20) NOT NULL,

    order_date DATE NOT NULL,

    transaction_timestamp TIMESTAMP NOT NULL,

    store_id VARCHAR(10) NOT NULL,

    product_id VARCHAR(10) NOT NULL,

    quantity INT NOT NULL,

    selling_price DECIMAL(8,2) NOT NULL,

    discount_amount DECIMAL(8,2),

    promotion_id VARCHAR(10),

    payment_method VARCHAR(20),

    cashier_id VARCHAR(10),

    refund_flag BOOLEAN,

    created_timestamp TIMESTAMP,

    CONSTRAINT fk_store
        FOREIGN KEY (store_id)
        REFERENCES stores(store_id),

    CONSTRAINT fk_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CONSTRAINT fk_promotion
        FOREIGN KEY (promotion_id)
        REFERENCES promotions(promotion_id)

);

--orders

CREATE TABLE orders (

    order_id VARCHAR(20) PRIMARY KEY,

    sales_date DATE NOT NULL,

    order_timestamp TIMESTAMP NOT NULL,

    store_id VARCHAR(10) NOT NULL,

    CONSTRAINT fk_orders_store
        FOREIGN KEY (store_id)
        REFERENCES stores(store_id)

);