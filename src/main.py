
import logging
import os

from monitoring.etl_monitor import check_etl_status
from .extract import extract_data
from .transform import transform_data
from .load import load_data

from monitoring.notification import (
    send_success_notification,
    send_failure_notification
)

os.makedirs("logs", exist_ok=True)
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/etl_pipeline.log"),
        logging.StreamHandler()
    ],
    force=True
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
        logging.info("Starting ETL monitoring")

        monitoring_status = check_etl_status()

        if not monitoring_status:
            logging.error("ETL monitoring failed")
            raise RuntimeError("ETL monitoring failed")

        logging.info("ETL monitoring completed successfully")
        logging.info("ETL pipeline completed successfully")

        send_success_notification()
        print("\n--- DATA QUALITY REPORT ---")

        for key, value in report.items():
            print(f"{key}: {value}")


    except Exception as error:
        logging.exception("ETL pipeline failed")
        send_failure_notification(str(error))
        raise


if __name__ == "__main__":
    run_pipeline()
