
from src import main
import pandas as pd

def test_pipeline_executes_all_stages(monkeypatch):

    calls = []

    # Sample data for testing
    raw_data = pd.DataFrame({"Order_ID": ["ORD001"]})
    clean_data = pd.DataFrame({"Order_ID": ["ORD001"]})
    rejected_data = pd.DataFrame(columns=["Order_ID"])

    report = {
        "initial_records": 100,
        "valid_records": 95,
        "rejected_records": 5
    }

    # Mock extraction
    def mock_extract_data():

        calls.append("extract")

        return raw_data

    # Mock transformation
    def mock_transform_data(data):

        calls.append("transform")

        assert data is raw_data

        return clean_data, rejected_data, report

    # Mock loading
    def mock_load_data(clean, rejected, quality_report):

        calls.append("load")

        assert clean is clean_data
        assert rejected is rejected_data
        assert quality_report == report

    # Replace actual functions with mock functions
    monkeypatch.setattr(
        main, "extract_data", mock_extract_data
    )

    monkeypatch.setattr(
        main, "transform_data", mock_transform_data
    )

    monkeypatch.setattr(
        main, "load_data", mock_load_data
    )

    monkeypatch.setattr(
        main, "check_etl_status", lambda: True
    )
    # Execute pipeline
    main.run_pipeline()

    # Verify execution order
    assert calls == ["extract", "transform", "load"]
