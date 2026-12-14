
import pandas as pd
import json
from pathlib import Path


def load_data(clean, rejected, report):

    # Create output directories
    processed_path = Path("data/processed")
    reports_path = Path("reports")

    processed_path.mkdir(parents=True, exist_ok=True)
    reports_path.mkdir(parents=True, exist_ok=True)

    # Save clean dataset
    clean.to_csv(
        processed_path / "cleaned_supply_chain_orders.csv",
        index=False
    )

    # Save rejected records
    rejected.to_csv(
        processed_path / "rejected_supply_chain_orders.csv",
        index=False
    )

    # Save quality report
    with open(
        reports_path / "data_quality_report.json",
        "w"
    ) as file:
        json.dump(report, file, indent=4)

    print("\nData loading completed!")
    print(f"Clean records: {len(clean)}")
    print(f"Rejected records: {len(rejected)}")
    print("Output files saved successfully.")
