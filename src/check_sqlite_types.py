
import sqlite3

db_path = r"E:\Data Analytics Project\database\supply_chain.db"

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Check declared column types
cursor.execute("PRAGMA table_info(supply_chain_orders)")

print("\n--- DATABASE COLUMN TYPES ---")

for column in cursor.fetchall():
    if column[1] in [
        "Order_Quantity",
        "Picked_Quantity",
        "Shipped_Quantity"
    ]:
        print(column[1], ":", column[2])

# Check actual stored data types
cursor.execute("""
    SELECT
        typeof(Order_Quantity),
        typeof(Picked_Quantity),
        typeof(Shipped_Quantity)
    FROM supply_chain_orders
    LIMIT 5
""")

print("\n--- ACTUAL STORED DATA TYPES ---")

for row in cursor.fetchall():
    print(row)

connection.close()
