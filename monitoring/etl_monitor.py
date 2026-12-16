
import os
import json
import logging
from datetime import datetime

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Log directory
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Monitoring log file
MONITOR_LOG = os.path.join(LOG_DIR, "etl_monitor.log")

# Configure logging
logging.basicConfig(
    filename=MONITOR_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_etl_status():

    report_path = os.path.join(
        BASE_DIR, "reports", "data_quality_report.json"
    )

    try:
        if not os.path.exists(report_path):
            raise FileNotFoundError("Data quality report not found")

        with open(report_path, "r") as file:
            report = json.load(file)

        valid_records = report.get("valid_records", 0)
        rejected_records = report.get("rejected_records", 0)
        initial_records = report.get("initial_records", 0)

        logging.info("ETL monitoring started")

        logging.info(f"Initial records: {initial_records}")
        logging.info(f"Valid records: {valid_records}")
        logging.info(f"Rejected records: {rejected_records}")

        logging.info("ETL monitoring completed successfully")

        print("ETL Monitoring: SUCCESS")
        print(f"Initial Records: {initial_records}")
        print(f"Valid Records: {valid_records}")
        print(f"Rejected Records: {rejected_records}")

        return True

    except Exception as error:
        logging.error(f"ETL monitoring failed: {error}")

        print("ETL Monitoring: FAILED")
        print(f"Error: {error}")

        return False


if __name__ == "__main__":
    check_etl_status()
