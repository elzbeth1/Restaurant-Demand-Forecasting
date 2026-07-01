import pandas as pd

products = pd.read_csv("data/raw/products.csv")
stores = pd.read_csv("data/raw/stores.csv")
calendar = pd.read_csv("data/raw/calendar.csv")
weather = pd.read_csv("data/raw/weather.csv")
promotions = pd.read_csv("data/raw/promotions.csv")
demand = pd.read_csv("data/raw/daily_customer_demand.csv")
orders = pd.read_csv("data/raw/orders.csv")
transactions = pd.read_csv("data/raw/sales_transactions.csv")


for name, df in {
    "products": products,
    "stores": stores,
    "calendar": calendar,
    "weather": weather,
    "promotions": promotions,
    "demand": demand,
    "orders": orders,
    "transactions": transactions
}.items():

    print("="*40)
    print(name.upper())
    print(df.shape)
    print(df.isnull().sum())


## check duplicates
print(products["product_id"].duplicated().sum())
print(stores["store_id"].duplicated().sum())
print(calendar["calendar_date"].duplicated().sum())
print(orders["order_id"].duplicated().sum())
print(transactions["transaction_id"].duplicated().sum())

# check promotion distribution
print(transactions["promotion_id"].value_counts(dropna=False))

#check payment methods
print("\nPayment Method Distribution")
print(transactions["payment_method"].value_counts(normalize=True))

# check refunds
print(transactions["refund_flag"].value_counts())
print()
print(transactions["refund_flag"].value_counts(normalize=True))



