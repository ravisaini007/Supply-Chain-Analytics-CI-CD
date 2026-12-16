
# Supply Chain Analytics – End-to-End Data Engineering & BI Project

## Project Overview

This project demonstrates an end-to-end Supply Chain Analytics solution built using Python, SQL, Power BI, and GitHub Actions.

The objective is to automate the process of extracting, cleaning, validating, and loading supply chain data, generate meaningful business insights using SQL, and visualize key performance indicators through an interactive Power BI dashboard.

The project also implements automated testing, ETL monitoring, logging, desktop notifications, and scheduled pipeline execution.

### Key Objectives

- Automate the ETL (Extract, Transform, Load) process using Python.
- Clean and validate raw supply chain data.
- Store processed data in a SQLite database.
- Analyze operational performance using SQL queries.
- Build interactive Power BI dashboards.
- Implement automated testing using Pytest.
- Configure Continuous Integration (CI) using GitHub Actions.
- Monitor ETL execution and generate success/failure notifications.
- Schedule automated daily pipeline execution using Windows Task Scheduler.


---

## Project Architecture

The project follows a modular ETL architecture that automates the complete data processing workflow.

### ETL Workflow

1. **Extract:** Read raw supply chain data from the source Excel file using Python and Pandas.
2. **Transform:** Remove duplicate records, handle missing values, validate data types, and identify invalid records.
3. **Load:** Store clean and rejected records in the appropriate output files and load processed data into SQLite.
4. **Data Quality Reporting:** Generate a JSON report containing record counts and data quality metrics.
5. **Monitoring:** Check ETL execution status and data quality results.
6. **Notification:** Generate Windows desktop notifications for successful or failed pipeline execution.
7. **Analytics:** Execute SQL queries to calculate business KPIs.
8. **Visualization:** Present supply chain insights through Power BI dashboards.

### Architecture Flow

```text
        Raw Supply Chain Excel Data
                    |
                    v
              Python ETL
                    |
          +---------+---------+
          |                   |
          v                   v
      Extraction          Transformation
                              |
                    Data Cleaning & Validation
                              |
                    +---------+---------+
                    |                   |
                    v                   v
               Clean Data          Rejected Data
                    |
                    v
              SQLite Database
                    |
          +---------+---------+
          |                   |
          v                   v
       SQL Analysis       Power BI Dashboard
                              |
                              v
                     Business Insights

       Supporting Components:
       - Pytest: Automated Testing
       - GitHub Actions: CI Pipeline
       - ETL Monitoring & Logging
       - Windows Desktop Notifications
       - Windows Task Scheduler
```


---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.14 |
| Data Processing | Pandas, NumPy |
| Database | SQLite |
| Query Language | SQL |
| Data Visualization | Microsoft Power BI |
| Automated Testing | Pytest |
| CI/CD | GitHub Actions |
| Version Control | Git, GitHub |
| Notifications | Winotify |
| Scheduling | Windows Task Scheduler |
| Logging & Monitoring | Python Logging, Custom ETL Monitoring |

### Python Libraries

- `pandas` – Data manipulation and transformation.
- `numpy` – Numerical operations.
- `sqlalchemy` – Database connectivity and loading.
- `openpyxl` – Excel file processing.
- `pytest` – Automated testing.
- `winotify` – Windows desktop notifications.


---

## Project Structure

```text
Supply-Chain-Analytics-CI-CD/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│
├── logs/
│
├── monitoring/
│   ├── etl_monitor.py
│   └── notification.py
│
├── reports/
│
├── sql/
│   ├── 01_basic_analysis.sql
│   ├── 02_fulfillment_analysis.sql
│   ├── 03_warehouse_analysis.sql
│   ├── 04_monthly_trends.sql
│   ├── 05_delivery_performance.sql
│   └── 06_product_analysis.sql
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── tests/
│   ├── test_transform.py
│   └── test_pipeline.py
│
├── Supply_Chain.pbix
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `data/`, `database/`, `logs/`, and `reports/` folders are excluded from Git where appropriate through `.gitignore`. The structure above represents the local project layout.


---

## ETL Process

The ETL pipeline is developed using a modular Python architecture.

### 1. Extraction

- Reads raw supply chain data from an Excel file.
- Loads the data into a Pandas DataFrame.
- Captures the initial record count.

### 2. Transformation

The transformation module performs:

- Duplicate Order ID removal.
- Missing value handling.
- Column name and text value cleaning.
- Date and numeric datatype conversion.
- Business rule validation.
- Fulfillment rate calculation.
- Delivery delay calculation.
- On-time delivery identification.
- Order month extraction.

### 3. Loading

The loading module:

- Saves cleaned records as CSV.
- Saves rejected records separately.
- Generates a JSON data quality report.
- Loads processed records into the SQLite database.

## Data Quality Checks

The pipeline validates supply chain records against multiple business rules.

| Validation | Description |
|---|---|
| Duplicate Records | Removes duplicate Order IDs. |
| Missing Values | Identifies missing or invalid required values. |
| Quantity Validation | Rejects zero, negative, or missing order quantities. |
| Fulfillment Validation | Ensures picked quantity does not exceed ordered quantity and shipped quantity does not exceed picked quantity. |
| Date Validation | Checks invalid date sequences. |
| Delivery Validation | Checks delivery dates against order status. |
| Status Validation | Accepts only valid order statuses. |
| Cost Validation | Rejects missing or negative shipping costs. |

### Data Quality Results

The processed dataset produced the following results:

| Metric | Result |
|---|---:|
| Initial Records | 10,025 |
| Duplicate Records Removed | 25 |
| Records After Deduplication | 10,000 |
| Valid Records | 10,000 |
| Rejected Records | 0 |
| Final Columns | 17 |



---

## SQL Analytics

SQL queries are used to analyze supply chain operations and calculate key business performance indicators.

### Key Analysis Areas

- Overall order and shipment analysis.
- Warehouse-wise order fulfillment.
- Product-wise shipping performance.
- Monthly order trends.
- Delivery performance and delays.
- Shipping cost analysis.
- Regional fulfillment performance.

### Key Business Metrics

| KPI | Value |
|---|---:|
| Total Orders | 10,000 |
| Total Ordered Quantity | 503,240 |
| Total Shipped Quantity | 417,237 |
| Overall Fulfillment Rate | 82.91% |
| On-Time Delivery | 31.72% |
| Total Shipping Cost | 7,787,214.31 |

## Power BI Dashboard

An interactive Power BI dashboard was developed to visualize supply chain performance across four pages.

### Dashboard Pages

**1. Executive Overview**
- Total Orders
- Total Ordered Quantity
- Total Shipped Quantity
- Fulfillment Rate
- On-Time Delivery
- Shipping Cost

**2. Warehouse Analysis**
- Warehouse-wise order quantity.
- Shipped versus not shipped quantity.
- Warehouse fulfillment performance.
- Warehouse comparison.

**3. Delivery Performance**
- On-time delivery percentage by region.
- Average delivery delay.
- Delivery performance analysis.
- Order delivery status.

**4. Product Analysis**
- Product-wise order quantity.
- Product-wise shipped and not shipped quantity.
- Product fulfillment rate.
- Shipping cost by product SKU.


---

## Dashboard Preview

### 1. Executive Overview

![Executive Overview](screenshots/executive_overview.png)

### 2. Warehouse Analysis

![Warehouse Analysis](screenshots/warehouse_analysis.png)

### 3. Delivery Performance

![Delivery Performance](screenshots/delivery_performance.png)

### 4. Product Analysis

![Product Analysis](screenshots/product_analysis.png)


---

## Automated Testing

The project uses Pytest to validate the ETL pipeline and data transformation logic.

### Test Coverage

The project includes 12 automated tests:

**Transformation Tests**
- Invalid and missing quantity validation.
- Duplicate Order ID removal.
- Fulfillment quantity validation.
- Date sequence validation.
- Delivery date validation.
- Order status validation.
- Shipping cost validation.
- Fulfillment rate calculation.
- Delivery delay calculation.
- On-time delivery calculation.

**Pipeline Integration Test**
- Verifies extraction, transformation, and loading stages.
- Uses mocked functions to test pipeline execution.

### Run Tests Locally

Execute the following command from the project root:

```bash
python -m pytest -v
```

All 12 tests pass successfully.

## Continuous Integration – GitHub Actions

GitHub Actions is configured to automatically execute the test suite whenever code is pushed to the `main` branch or a pull request targets `main`.

### CI Pipeline Workflow

1. Checkout the GitHub repository.
2. Set up Python 3.14.
3. Install project dependencies.
4. Execute automated tests using Pytest.
5. Report the workflow result.

The CI pipeline runs on an Ubuntu environment and verifies the project's automated tests.

Windows desktop notifications are skipped on non-Windows systems.


---

## ETL Monitoring and Logging

The project includes a custom monitoring module to track ETL execution and data quality results.

### Monitoring Features

- Checks whether the data quality report exists.
- Reads record counts from the report.
- Identifies successful or failed monitoring status.
- Logs monitoring results.
- Raises an error if monitoring fails.

### Logging

Python's logging module records pipeline execution details, including:

- ETL pipeline start and completion.
- Extraction and transformation results.
- Loading status.
- Monitoring results.
- Error messages and exceptions.

### Desktop Notifications

The project uses Winotify to display Windows desktop notifications.

Two notification types are implemented:

- **Success Notification:** Displayed when the ETL pipeline completes successfully.
- **Failure Notification:** Displayed when the pipeline encounters an error.

Notifications are enabled on Windows. They are skipped on Linux environments such as GitHub Actions.

## Automated Scheduling

Windows Task Scheduler is configured to execute the ETL pipeline automatically every day at 4:00 PM.

### Scheduling Configuration

| Setting | Configuration |
|---|---|
| Task Name | Supply Chain ETL Automation |
| Trigger | Daily |
| Execution Time | 4:00 PM |
| Python Environment | Project Virtual Environment |
| Execution Command | `python -m src.main` |

### Manual Execution

Run the following command from the project root:

```bash
python -m src.main
```

This starts the complete ETL workflow, including extraction, transformation, loading, monitoring, and notifications.


---

## Installation and Setup

Follow these steps to set up and execute the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ravisaini007/Supply-Chain-Analytics-CI-CD.git
```

### 2. Navigate to the Project Directory

```bash
cd Supply-Chain-Analytics-CI-CD
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the ETL Pipeline

```bash
python -m src.main
```

### 7. Run Automated Tests

```bash
python -m pytest -v
```

### 8. Explore the Power BI Dashboard

Open `Supply_Chain.pbix` using Microsoft Power BI Desktop.

### Prerequisites

- Python 3.14
- Microsoft Power BI Desktop
- Git
- Windows OS for desktop notifications and Task Scheduler


---

## Project Outcomes

This project demonstrates the implementation of a complete supply chain analytics workflow, combining data engineering, database management, business intelligence, and automation.

### Key Achievements

- Processed 10,025 raw records through an automated ETL pipeline.
- Removed 25 duplicate records and retained 10,000 valid records.
- Implemented multiple data quality and business rule validations.
- Stored processed supply chain data in SQLite.
- Developed SQL queries to analyze operational KPIs.
- Built a four-page interactive Power BI dashboard.
- Implemented 12 automated tests using Pytest.
- Configured GitHub Actions for Continuous Integration.
- Implemented ETL monitoring, logging, and Windows notifications.
- Automated daily ETL execution using Windows Task Scheduler.

## Conclusion

The project provides an end-to-end solution for processing and analyzing supply chain data.

By combining Python, SQL, Power BI, automated testing, and CI practices, it demonstrates how raw operational data can be transformed into meaningful business insights through a structured and automated analytics workflow.

---

## Author

**Ravi Saini**

Data Analyst | SQL | Python | Power BI | Business Intelligence

GitHub: [ravisaini007](https://github.com/ravisaini007)

