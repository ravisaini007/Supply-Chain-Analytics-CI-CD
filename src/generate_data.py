import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible data generation
np.random.seed(42)

# Number of records
N = 10000

# Master data
warehouses = ["Delhi", "Mumbai", "Bangalore", "Chennai", "Pune"]
regions = ["North", "South", "East", "West", "Central"]

products = ["SKU101", "SKU102", "SKU103", "SKU104", "SKU105",
            "SKU106", "SKU107", "SKU108", "SKU109", "SKU110"]

statuses = ["Delivered", "Shipped", "Processing", "Cancelled"]

# Generate order dates
order_dates = pd.to_datetime(
    np.random.choice(
        pd.date_range("2025-01-01", "2026-11-30"),
        N
    )
)

# Generate order quantities
order_qty = np.random.randint(1, 101, N)

# Generate order statuses
order_status = np.random.choice(
    statuses,
    N,
    p=[0.65, 0.15, 0.15, 0.05]
)

# Generate picked quantities
picked_qty = []

for qty, status in zip(order_qty, order_status):
    if status == "Cancelled":
        picked_qty.append(0)
    elif status == "Processing":
        picked_qty.append(np.random.randint(0, qty + 1))
    else:
        picked_qty.append(qty)

# Generate shipped quantities
shipped_qty = []

for qty, picked, status in zip(
    order_qty, picked_qty, order_status
):
    if status == "Delivered":
        shipped_qty.append(picked)
    elif status == "Shipped":
        shipped_qty.append(picked)
    elif status == "Processing":
        shipped_qty.append(
            np.random.randint(0, picked + 1)
        )
    else:
        shipped_qty.append(0)

# Generate delivery dates
expected_dates = []
delivery_dates = []

for date, status in zip(order_dates, order_status):

    expected = date + pd.Timedelta(
        days=np.random.randint(3, 9)
    )

    expected_dates.append(expected)

    if status == "Delivered":
        actual = expected + pd.Timedelta(
            days=np.random.randint(-2, 7)
        )
    else:
        actual = pd.NaT

    delivery_dates.append(actual)

# Create dataset
df = pd.DataFrame({
    "Order_ID": [f"ORD{i:05d}" for i in range(1, N + 1)],
    "Customer_ID": [
        f"CUST{np.random.randint(1000, 5000)}"
        for _ in range(N)
    ],
    "Product_SKU": np.random.choice(products, N),
    "Warehouse": np.random.choice(warehouses, N),
    "Order_Date": order_dates,
    "Order_Quantity": order_qty,
    "Picked_Quantity": picked_qty,
    "Shipped_Quantity": shipped_qty,
    "Expected_Delivery_Date": expected_dates,
    "Delivery_Date": delivery_dates,
    "Order_Status": order_status,
    "Shipping_Cost": np.round(
        np.random.uniform(50, 1500, N), 2
    ),
    "Region": np.random.choice(regions, N)
})

# Introduce realistic data-quality issues
missing_customers = np.random.choice(
    df.index, 100, replace=False
)
df.loc[missing_customers, "Customer_ID"] = None

missing_warehouses = np.random.choice(
    df.index, 50, replace=False
)
df.loc[missing_warehouses, "Warehouse"] = None

# Add 25 duplicate records intentionally
duplicates = df.sample(25, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Save raw dataset
output_path = Path("data/raw/supply_chain_orders.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Saved to: {output_path}")
