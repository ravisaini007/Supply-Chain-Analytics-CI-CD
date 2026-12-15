
import logging
import os

from .extract import extract_data
from .transform import transform_data
from .load import load_data

os.makedirs("logs", exist_ok=True)
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/etl_pipeline.log"),
        logging.StreamHandler()
    ]
)


def run_pipeline():

    try:
        logging.info("ETL pipeline started")

        # STEP 1: Extract
        raw_data = extract_data()

        logging.info(
            "Extraction completed: %s records",
            len(raw_data)
        )

        # STEP 2: Transform
        clean, rejected, report = transform_data(
            raw_data
        )

        logging.info("Transformation completed")

        # STEP 3: Load
        load_data(clean, rejected, report)

        logging.info("ETL pipeline completed successfully")

        print("\n--- DATA QUALITY REPORT ---")

        for key, value in report.items():
            print(f"{key}: {value}")

    except Exception:
        logging.exception("ETL pipeline failed")
        raise


if __name__ == "__main__":
    run_pipeline()
