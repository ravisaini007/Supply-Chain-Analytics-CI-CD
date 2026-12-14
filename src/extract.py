
import pandas as pd
from pathlib import Path


def extract_data():

    file_path = Path("data/raw/supply_chain_orders.csv")

    # Check whether the source file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Source dataset not found: {file_path}"
        )

    # Extract raw data
    df = pd.read_csv(file_path)

    print("Extraction completed successfully!")
    print(f"Records extracted: {len(df)}")

    return df


if __name__ == "__main__":
    data = extract_data()
    print(data.head(5))
