import pandas as pd
import sqlite3
from data_tools import fillna_text, to_numeric, strip_whitespace

customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

customers = to_numeric(customers, ["customer_id"])
orders = to_numeric(orders, ["order_id", "customer_id", "quantity", "price"])

orders = strip_whitespace(orders)
customers = strip_whitespace(customers)

customers = fillna_text(customers)
orders = fillna_text(orders)

orders["price"] = orders["price"].fillna(orders["price"].median())
orders["quantity"] = orders["quantity"].fillna(0)

customers = customers.dropna(subset=["customer_id"])
orders = orders.dropna(subset=["order_id", "customer_id"])

orders["total"] = orders["price"] * orders["quantity"]

conn = sqlite3.connect("analytics.db")
cursor = conn.cursor()

customers.to_sql("customers", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)

cursor.execute("""
    SELECT customers.name, SUM(orders.total) as revenue
    FROM customers
    LEFT JOIN orders ON customers.customer_id = orders.customer_id
    GROUP BY customers.name
""")
customer_revenues = pd.DataFrame(cursor.fetchall(), columns=["name", "revenue"])
print(customer_revenues)

cursor.execute("""
    SELECT customers.name, SUM(orders.total) as revenue
    FROM customers
    LEFT JOIN orders ON customers.customer_id = orders.customer_id
    GROUP BY customers.name
    ORDER BY revenue DESC
    LIMIT 3
""")
top_customers = pd.DataFrame(cursor.fetchall(), columns=["name", "revenue"])
print(top_customers)

cursor.execute("""
    SELECT orders.order_id, orders.customer_id, orders.product, orders.quantity, orders.price, orders.order_date
    FROM customers
    INNER JOIN orders ON customers.customer_id = orders.customer_id
    WHERE customers.city = 'Copenhagen'
""")
Copenhagen_orders = pd.DataFrame(cursor.fetchall(), columns=["order_id", "customer_id", "product", "quantity", "price", "order_date"])
print(Copenhagen_orders)

customer_revenues.to_csv("customer_revenues.csv", index=False)

conn.close()








