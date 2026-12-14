
import pandas as pd

from sqlalchemy import Integer
from .database import engine
from pathlib import Path

# Locate cleaned CSV
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_supply_chain_orders.csv"
)

# Read cleaned data
df = pd.read_csv(CSV_PATH)

# Load data into SQLite
df.to_sql(
    name="supply_chain_orders",
    con=engine,
    if_exists="replace",
    index=False,
    dtype={
        "Order_Quantity": Integer(),
        "Picked_Quantity": Integer(),
        "Shipped_Quantity": Integer()
    }

)

print("Data loaded into SQLite successfully!")
print("Total records loaded:", len(df))
