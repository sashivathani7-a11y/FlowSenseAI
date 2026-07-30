import sqlite3
import pandas as pd

# Load engineered dataset
df = pd.read_csv("data/processed/traffic_data_cleaned.csv")

# Connect to SQLite database
conn = sqlite3.connect("database/traffic.db")

# Store dataframe
df.to_sql(
    "traffic_data",
    conn,
    if_exists="replace",
    index=False
)

print("Dataset stored successfully!")

# Check row count
cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM traffic_data LIMIT 5"
)

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()