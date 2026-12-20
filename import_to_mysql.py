
import pandas as pd
import mysql.connector

# Read processed CSV
df = pd.read_csv(
    "data/processed/superstore_processed.csv",
    parse_dates=["Order Date", "Ship Date"]
)

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Pranathi0212",
    database="retail_sales_db"
)

cursor = connection.cursor()

# Prepare INSERT query
columns = [
    "Row ID", "Order ID", "Order Date", "Ship Date",
    "Ship Mode", "Customer ID", "Customer Name", "Segment",
    "City", "State", "Country", "Postal Code", "Market",
    "Region", "Product ID", "Category", "Sub-Category",
    "Product Name", "Sales", "Quantity", "Discount",
    "Profit", "Shipping Cost", "Order Priority", "Year", "Month"
]

column_names = ", ".join(f"`{col}`" for col in columns)
placeholders = ", ".join(["%s"] * len(columns))

query = f"INSERT INTO superstore ({column_names}) VALUES ({placeholders})"

# Convert missing values to None
df = df.astype(object).where(pd.notna(df), None)

records = [
    tuple(row)
    for row in df[columns].itertuples(index=False, name=None)
]

# Insert in batches
batch_size = 1000

for i in range(0, len(records), batch_size):
    cursor.executemany(query, records[i:i + batch_size])
    connection.commit()
    print(f"Inserted {min(i + batch_size, len(records))} / {len(records)} rows")

cursor.close()
connection.close()

print("Import completed!")
