
import pandas as pd

# Read raw dataset
df = pd.read_csv("data/raw/supply_chain_orders.csv")

print("\n--- DATASET OVERVIEW ---")
print(df.shape)

print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- COLUMN INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

print("\n--- ORDER STATUS DISTRIBUTION ---")
print(df["Order_Status"].value_counts())
