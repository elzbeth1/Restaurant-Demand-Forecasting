import pandas as pd
import numpy as np
import random

from pathlib import Path
from datetime import datetime, timedelta

# ====================================================
# PROJECT CONFIGURATION
# ====================================================

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2023, 3, 31)

RANDOM_SEED = 42

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA = PROJECT_ROOT / "data" / "raw"

RAW_DATA.mkdir(parents=True, exist_ok=True)



# ====================================================
# PRODUCT MASTER DATA
# ====================================================

PRODUCTS = [

    ("P001", "Full English Breakfast", "Breakfast", "Breakfast", 9.99, 3.80, "R001", 18, True),
    ("P002", "Large Breakfast", "Breakfast", "Breakfast", 11.99, 4.60, "R002", 14, True),
    ("P003", "Eggs Benedict", "Breakfast", "Breakfast", 8.99, 3.20, "R003", 12, True),
    ("P004", "Toast & Butter", "Breakfast", "Breakfast", 3.99, 1.00, "R004", 8, True),
    ("P005", "Coffee", "Beverage", "Breakfast", 2.99, 0.40, "R005", 20, True),
    ("P006", "Tea", "Beverage", "Breakfast", 2.49, 0.30, "R006", 15, True),
    ("P007", "Latte", "Beverage", "Breakfast", 3.49, 0.60, "R007", 18, True),

    ("P008", "Chicken Burger", "Main", "Main", 10.99, 4.50, "R008", 20, True),
    ("P009", "Beef Burger", "Main", "Main", 11.99, 5.10, "R009", 16, True),
    ("P010", "Fish & Chips", "Main", "Main", 12.99, 5.80, "R010", 18, True),
    ("P011", "Margherita Pizza", "Main", "Main", 11.49, 4.80, "R011", 15, True),
    ("P012", "Pepperoni Pizza", "Main", "Main", 12.49, 5.20, "R012", 13, True),
    ("P013", "Chicken Tikka Masala", "Main", "Main", 13.99, 6.20, "R013", 10, True),
    ("P014", "Steak", "Main", "Main", 16.99, 8.50, "R014", 8, True),
    ("P015", "Chicken Caesar Salad", "Main", "Main", 9.99, 3.90, "R015", 7, True),

    ("P016", "Fries", "Side", "Main", 3.99, 0.90, "R016", 18, True),
    ("P017", "Garlic Bread", "Side", "Main", 4.49, 1.10, "R017", 10, True),

    ("P018", "Brownie", "Dessert", "Main", 4.99, 1.30, "R018", 10, True),
    ("P019", "Brownie with Ice Cream", "Dessert", "Main", 5.99, 1.80, "R019", 8, True),
    ("P020", "Fruit Salad", "Dessert", "Main", 4.49, 1.40, "R020", 5, True)

]

def generate_products():

    columns = [

        "product_id",
        "product_name",
        "category",
        "meal_period",
        "selling_price",
        "cost_price",
        "recipe_id",
        "popularity_score",
        "active_flag"

    ]

    df = pd.DataFrame(PRODUCTS, columns=columns)

    df.to_csv(
        RAW_DATA / "products.csv",
        index=False
    )

    print("✓ products.csv generated")

# ====================================================
# GENERATE STORES
# ====================================================

def generate_stores():

    stores = [

        (
            "S001",
            "Newcastle City Centre",
            "Newcastle",
            "North East",
            180,
            200,
            "2021-01-01",
            True
        ),

        (
            "S002",
            "Gateshead Metro Centre",
            "Gateshead",
            "North East",
            150,
            170,
            "2021-06-15",
            True
        ),

        (
            "S003",
            "Durham Market Place",
            "Durham",
            "North East",
            140,
            140,
            "2022-02-10",
            True
        ),

        (
            "S004",
            "Sunderland High Street",
            "Sunderland",
            "North East",
            170,
            160,
            "2022-10-01",
            True
        ),

        (
            "S005",
            "Middlesbrough Centre",
            "Middlesbrough",
            "North East",
            160,
            150,
            "2022-05-20",
            True
        )

    ]

    columns = [

        "store_id",
        "store_name",
        "city",
        "region",
        "seating_capacity",
        "base_customers",
        "opening_date",
        "active_flag"

    ]

    df = pd.DataFrame(stores, columns=columns)

    df.to_csv(
        RAW_DATA / "stores.csv",
        index=False
    )

    print("✓ stores.csv generated")

# ====================================================
# GENERATE PROMOTIONS
# ====================================================

def generate_promotions():

    promotions = [

        (
            "PR001",
            "Breakfast Combo",
            "Breakfast",
            15,
            "2023-01-01",
            "2023-03-31"
        ),

        (
            "PR002",
            "Burger Meal Deal",
            "Main",
            20,
            "2023-01-01",
            "2023-03-31"
        ),

        (
            "PR003",
            "Pizza Tuesday",
            "Main",
            15,
            "2023-01-01",
            "2023-03-31"
        ),

        (
            "PR004",
            "Coffee & Cake",
            "Beverage",
            10,
            "2023-01-15",
            "2023-02-28"
        ),

        (
            "PR005",
            "Dessert Deal",
            "Dessert",
            15,
            "2023-02-01",
            "2023-03-31"
        )

    ]

    columns = [

        "promotion_id",
        "promotion_name",
        "applicable_category",
        "discount_percentage",
        "start_date",
        "end_date"

    ]

    promotions_df = pd.DataFrame(promotions, columns=columns)

    promotions_df["start_date"] = pd.to_datetime(
        promotions_df["start_date"]
    ).dt.date

    promotions_df["end_date"] = pd.to_datetime(
        promotions_df["end_date"]
    ).dt.date

    promotions_df.to_csv(
        RAW_DATA / "promotions.csv",
        index=False
    )

    print("✓ promotions.csv generated")

# ====================================================
# ORDER GENERATION HELPERS
# ====================================================

def generate_order_time(current_date):

    period = random.choices(

        ["breakfast", "lunch", "afternoon", "dinner"],

        weights=[15, 35, 15, 35],

        k=1

    )[0]

    if period == "breakfast":

        hour = random.randint(8,11)

    elif period == "lunch":

        hour = random.randint(12,14)

    elif period == "afternoon":

        hour = random.randint(15,17)

    else:

        hour = random.randint(18,22)

    minute = random.randint(0,59)

    second = random.randint(0,59)

    return datetime(

        current_date.year,

        current_date.month,

        current_date.day,

        hour,

        minute,

        second

    )

# ====================================================
# GENERATE ORDERS
# ====================================================

def generate_orders():

    demand_df = pd.read_csv(RAW_DATA / "daily_customer_demand.csv")

    orders = []

    order_counter = 100001

    for _, row in demand_df.iterrows():

        current_date = pd.to_datetime(row["sales_date"])

        store_id = row["store_id"]

        expected_customers = int(row["expected_customers"])

        for _ in range(expected_customers):

            order_timestamp = generate_order_time(current_date)

            orders.append({

                "order_id": f"ORD{order_counter}",

                "sales_date": current_date.date(),

                "order_timestamp": order_timestamp,

                "store_id": store_id

            })

            order_counter += 1

    orders_df = pd.DataFrame(orders)

    orders_df.to_csv(

        RAW_DATA / "orders.csv",

        index=False

    )

    print(f"✓ orders.csv generated ({len(orders_df):,} orders)")

# ====================================================
# ORDER TEMPLATES
# ====================================================

BREAKFAST_COMBOS = [
    ["P001", "P005"],      # Full Breakfast + Coffee
    ["P002", "P006"],      # Large Breakfast + Tea
    ["P003", "P005"],      # Eggs Benedict + Coffee
    ["P004", "P006"],      # Toast & Butter + Tea
    ["P005"],              # Coffee only
    ["P007"]               # Latte only
]

MAIN_COMBOS = [
    ["P008", "P016"],      # Chicken Burger + Fries
    ["P009", "P016"],      # Beef Burger + Fries
    ["P010"],              # Fish & Chips
    ["P011", "P017"],      # Margherita Pizza + Garlic Bread
    ["P012", "P017"],      # Pepperoni Pizza + Garlic Bread
    ["P013"],              # Chicken Tikka Masala
    ["P014"],              # Steak
    ["P015"]               # Caesar Salad
]

DESSERTS = [
    "P018",
    "P019",
    "P020"
]

# ====================================================
# GENERATE CALENDER
# ====================================================

def generate_calendar():

    calendar = []

    current_date = START_DATE

    while current_date <= END_DATE:

        calendar.append({

            "calendar_date": current_date.date(),

            "day_of_week": current_date.strftime("%A"),

            "month": current_date.month,

            "quarter": (current_date.month - 1) // 3 + 1,

            "weekend_flag": current_date.weekday() >= 5,

            "bank_holiday": current_date.date() == datetime(2023, 1, 2).date()

        })

        current_date += timedelta(days=1)

    calendar_df = pd.DataFrame(calendar)

    calendar_df.to_csv(
        RAW_DATA / "calendar.csv",
        index=False
    )

    print("✓ calendar.csv generated")

# ====================================================
# GENERATE WEATHER
# ====================================================

def generate_weather():

    stores_df = pd.read_csv(RAW_DATA / "stores.csv")

    cities = stores_df["city"].unique()

    weather_records = []

    current_date = START_DATE

    while current_date <= END_DATE:

        # -----------------------------
        # Regional weather for the day
        # -----------------------------

        month = current_date.month

        if month == 1:

            condition = random.choices(
                ["Cloudy", "Light Rain", "Heavy Rain", "Sunny"],
                weights=[45, 30, 15, 10],
                k=1
            )[0]

            base_temp = random.uniform(2, 7)

        elif month == 2:

            condition = random.choices(
                ["Cloudy", "Light Rain", "Heavy Rain", "Sunny"],
                weights=[40, 30, 10, 20],
                k=1
            )[0]

            base_temp = random.uniform(3, 8)

        else:

            condition = random.choices(
                ["Cloudy", "Light Rain", "Heavy Rain", "Sunny"],
                weights=[35, 25, 10, 30],
                k=1
            )[0]

            base_temp = random.uniform(6, 12)

        # Rainfall based on weather condition

        if condition == "Sunny":
            base_rain = 0

        elif condition == "Cloudy":
            base_rain = round(random.uniform(0, 0.5), 1)

        elif condition == "Light Rain":
            base_rain = round(random.uniform(0.5, 3), 1)

        else:
            base_rain = round(random.uniform(3, 10), 1)

        # ------------------------------------
        # Slight variation for each city
        # ------------------------------------

        for city in cities:

            city_temp = round(base_temp + random.uniform(-0.5, 0.5), 1)

            city_rain = max(
                0,
                round(base_rain + random.uniform(-0.5, 0.5), 1)
            )

            weather_records.append({

                "weather_date": current_date.date(),

                "city": city,

                "max_temperature": city_temp,

                "rainfall_mm": city_rain,

                "weather_condition": condition

            })

        current_date += timedelta(days=1)

    weather_df = pd.DataFrame(weather_records)

    weather_df.to_csv(
        RAW_DATA / "weather.csv",
        index=False
    )

    print("✓ weather.csv generated")

# ====================================================
# DEMAND MULTIPLIERS
# ====================================================

DAY_MULTIPLIER = {

    "Monday": 0.85,
    "Tuesday": 0.90,
    "Wednesday": 1.00,
    "Thursday": 1.10,
    "Friday": 1.25,
    "Saturday": 1.40,
    "Sunday": 1.15

}

WEATHER_MULTIPLIER = {

    "Sunny": 1.03,
    "Cloudy": 1.00,
    "Light Rain": 0.98,
    "Heavy Rain": 0.95

}

PROMOTION_MULTIPLIER = 1.08

BANK_HOLIDAY_MULTIPLIER = 1.10


# ====================================================
# CALCULATE DAILY CUSTOMER DEMAND
# ====================================================

def calculate_daily_customer_demand():

    stores = pd.read_csv(RAW_DATA / "stores.csv")
    calendar = pd.read_csv(RAW_DATA / "calendar.csv")
    weather = pd.read_csv(RAW_DATA / "weather.csv")
    promotions = pd.read_csv(RAW_DATA / "promotions.csv")

    calendar["calendar_date"] = pd.to_datetime(calendar["calendar_date"])
    weather["weather_date"] = pd.to_datetime(weather["weather_date"])
    promotions["start_date"] = pd.to_datetime(promotions["start_date"])
    promotions["end_date"] = pd.to_datetime(promotions["end_date"])

    demand_records = []

    for _, cal in calendar.iterrows():

        current_date = cal["calendar_date"]

        day_multiplier = DAY_MULTIPLIER[cal["day_of_week"]]

        holiday_multiplier = (
            BANK_HOLIDAY_MULTIPLIER
            if cal["bank_holiday"]
            else 1.0
        )

        active_promotion = False

        if (
            (
                promotions["start_date"] <= current_date
            ) &
            (
                promotions["end_date"] >= current_date
            )
        ).any():

            active_promotion = True

        promotion_multiplier = (
            PROMOTION_MULTIPLIER
            if active_promotion
            else 1.0
        )

        for _, store in stores.iterrows():

            city_weather = weather[
                (weather["weather_date"] == current_date) &
                (weather["city"] == store["city"])
            ].iloc[0]

            weather_multiplier = WEATHER_MULTIPLIER[
                city_weather["weather_condition"]
            ]

            noise = random.uniform(0.95, 1.05)

            expected_customers = round(

                store["base_customers"]

                * day_multiplier

                * holiday_multiplier

                * promotion_multiplier

                * weather_multiplier

                * noise

            )

            demand_records.append({

                "sales_date": current_date.date(),

                "store_id": store["store_id"],

                "city": store["city"],

                "expected_customers": expected_customers,

                "weather_condition": city_weather["weather_condition"],

                "max_temperature": city_weather["max_temperature"],

                "rainfall_mm": city_weather["rainfall_mm"],

                "weekend_flag": cal["weekend_flag"],

                "bank_holiday": cal["bank_holiday"],

                "promotion_active": active_promotion

            })

    demand_df = pd.DataFrame(demand_records)

    demand_df.to_csv(
        RAW_DATA / "daily_customer_demand.csv",
        index=False
    )

    print(
        f"✓ daily_customer_demand.csv generated ({len(demand_df)} rows)"
    )



# ====================================================
# GENERATE SALES TRANSACTIONS
# ====================================================

def generate_transactions():

    orders = pd.read_csv(RAW_DATA / "orders.csv")
    products = pd.read_csv(RAW_DATA / "products.csv")
    promotions = pd.read_csv(RAW_DATA / "promotions.csv")

    products_lookup = products.set_index("product_id").to_dict("index")

    promotions["start_date"] = pd.to_datetime(promotions["start_date"])
    promotions["end_date"] = pd.to_datetime(promotions["end_date"])

    cashier_ids = ["C001", "C002", "C003", "C004", "C005"]

    transactions = []

    transaction_id = 1

    for _, order in orders.iterrows():

        order_timestamp = pd.to_datetime(order["order_timestamp"])
        order_date = order_timestamp.date()

        hour = order_timestamp.hour

        # -----------------------------------------
        # Choose meal
        # -----------------------------------------

        if hour < 12:

            combo = random.choice(BREAKFAST_COMBOS).copy()

        else:

            combo = random.choice(MAIN_COMBOS).copy()

            if random.random() < 0.25:

                combo.append(random.choice(DESSERTS))

        payment_method = random.choices(

            ["Card", "Cash"],

            weights=[85, 15],

            k=1

        )[0]

        refund_flag = random.choices(

            [False, True],

            weights=[99, 1],

            k=1

        )[0]

        cashier_id = random.choice(cashier_ids)

        active_promotions = promotions[

            (promotions["start_date"] <= order_timestamp) &
            (promotions["end_date"] >= order_timestamp)

        ]

        for product_id in combo:

            product = products_lookup[product_id]

            quantity = random.choices(

                [1, 2],

                weights=[90, 10],

                k=1

            )[0]

            promotion_id = None
            discount_amount = 0.0

            applicable = active_promotions[

                active_promotions["applicable_category"]
                == product["category"]

            ]

            if not applicable.empty:

                promo = applicable.sample(1).iloc[0]

                promotion_id = promo["promotion_id"]

                discount_amount = round(

                    product["selling_price"]
                    * quantity
                    * promo["discount_percentage"]
                    / 100,

                    2

                )

            transactions.append({

                "transaction_id": transaction_id,

                "order_id": order["order_id"],

                "order_date": order_date,

                "transaction_timestamp": order_timestamp,

                "store_id": order["store_id"],

                "product_id": product_id,

                "quantity": quantity,

                "selling_price": product["selling_price"],

                "discount_amount": discount_amount,

                "promotion_id": promotion_id,

                "payment_method": payment_method,

                "cashier_id": cashier_id,

                "refund_flag": refund_flag,

                "created_timestamp": order_timestamp

            })

            transaction_id += 1

    transactions_df = pd.DataFrame(transactions)

    transactions_df.to_csv(

        RAW_DATA / "sales_transactions.csv",

        index=False

    )

    print(
        f"✓ sales_transactions.csv generated ({len(transactions_df):,} rows)"
    )


def main():

    generate_products()

    generate_stores()

    generate_calendar()

    generate_weather()

    generate_promotions()

    calculate_daily_customer_demand()

    generate_orders()

    generate_transactions()

    print("\n===== DATA GENERATION COMPLETE =====")
    print("Products:", len(pd.read_csv(RAW_DATA / "products.csv")))
    print("Stores:", len(pd.read_csv(RAW_DATA / "stores.csv")))
    print("Calendar Days:", len(pd.read_csv(RAW_DATA / "calendar.csv")))
    print("Weather Records:", len(pd.read_csv(RAW_DATA / "weather.csv")))
    print("Orders:", len(pd.read_csv(RAW_DATA / "orders.csv")))


if __name__ == "__main__":
    main()