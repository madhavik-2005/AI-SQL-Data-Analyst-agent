import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv("data/sales_data.csv", encoding="latin1")

# Clean column names
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

# Create SQLite database
conn = sqlite3.connect("database/sales.db")

# Store table
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")
print(df.head())