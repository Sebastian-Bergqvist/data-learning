#This message changes this file
import pandas as pd
import sqlite3

df = pd.read_csv("raw_sales.csv")

df["price"] = df["price"].fillna(df["price"].median())
df["customer_name"] = df["customer_name"].fillna("Unknown")
df["total"] = df["price"] * df["quantity"]
df = df.dropna()

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

df.to_sql("sales", conn, if_exists="replace", index=False)

cursor.execute("""
    SELECT customer_name, SUM(total) as revenue
    FROM sales
    GROUP BY customer_name
""")
customer_revenue = pd.DataFrame(cursor.fetchall(), columns=["customer", "revenue"])
print(customer_revenue)

cursor.execute("""
    SELECT product, SUM(total) as revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC
    LIMIT 3
""")
top_product_revenue = pd.DataFrame(cursor.fetchall(), columns=["product", "revenue"])
print(top_product_revenue)

customer_revenue.to_csv("customer_revenue.csv", index=False)
top_product_revenue.to_csv("top_product_revenue.csv", index=False)

print("Exported results to CSV")

conn.close()
