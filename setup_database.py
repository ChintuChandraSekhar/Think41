import sqlite3
import pandas as pd

# Connect to SQLite database (or create one if it doesn't exist)
conn = sqlite3.connect("ecommerce.db")

# Load users.csv
users_df = pd.read_csv("users.csv")

# Load orders.csv
orders_df = pd.read_csv("orders.csv")

# Save DataFrames into the database
users_df.to_sql("users", conn, if_exists="replace", index=False)
orders_df.to_sql("orders", conn, if_exists="replace", index=False)

# Verify data load
print("Users Sample:")
print(pd.read_sql_query("SELECT * FROM users LIMIT 5", conn))

print("\nOrders Sample:")
print(pd.read_sql_query("SELECT * FROM orders LIMIT 5", conn))

# Close connection
conn.close()
