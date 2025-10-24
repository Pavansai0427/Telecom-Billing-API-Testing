import mysql.connector
import pandas as pd

# Connect to MySQL
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="rootpass123",
    database="telecom_billing"
)

# Export customers table
customers_df = pd.read_sql("SELECT * FROM customers", conn)
customers_df.to_csv("customers.csv", index=False)

# Export usage table
usage_df = pd.read_sql("SELECT * FROM customer_usage", conn)
usage_df.to_csv("usage.csv", index=False)

# Export billing table
billing_df = pd.read_sql("SELECT * FROM billing", conn)
billing_df.to_csv("billing.csv", index=False)

conn.close()
print("✅ Data exported to CSV files.")
