
import pandas as pd

from src.transform import transform_data


def test_invalid_quantity_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD001"],
        "Customer_ID": ["CUST1001"],
        "Product_SKU": ["SKU101"],
        "Warehouse": ["Delhi"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [-10],
        "Picked_Quantity": [5],
        "Shipped_Quantity": [5],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [100],
        "Region": ["North"]
    })

    clean, rejected, report = transform_data(df)

    assert len(rejected) == 1
    assert len(clean) == 0
    assert report["rejected_records"] == 1


def test_duplicate_order_id_is_removed():

    df = pd.DataFrame({
        "Order_ID": ["ORD002", "ORD002"],
        "Customer_ID": ["CUST1001", "CUST1002"],
        "Product_SKU": ["SKU101", "SKU102"],
        "Warehouse": ["Delhi", "Mumbai"],
        "Order_Date": ["2026-01-01", "2026-01-02"],
        "Order_Quantity": [100, 200],
        "Picked_Quantity": [100, 200],
        "Shipped_Quantity": [100, 200],
        "Expected_Delivery_Date": ["2026-01-05", "2026-01-06"],
        "Delivery_Date": ["2026-01-04", "2026-01-05"],
        "Order_Status": ["Delivered", "Delivered"],
        "Shipping_Cost": [100, 200],
        "Region": ["North", "West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 1
    assert len(rejected) == 0
    assert report["duplicate_records_removed"] == 1
    assert report["records_after_deduplication"] == 1


def test_missing_quantity_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD003"],
        "Customer_ID": ["CUST1003"],
        "Product_SKU": ["SKU103"],
        "Warehouse": ["Delhi"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [None],
        "Picked_Quantity": [5],
        "Shipped_Quantity": [5],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [100],
        "Region": ["North"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert report["rejected_records"] == 1
    assert "Invalid_Quantity" in rejected.iloc[0]["Rejection_Reason"]


def test_picked_quantity_cannot_exceed_order_quantity():

    df = pd.DataFrame({
        "Order_ID": ["ORD004"],
        "Customer_ID": ["CUST1004"],
        "Product_SKU": ["SKU104"],
        "Warehouse": ["Mumbai"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [120],
        "Shipped_Quantity": [100],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [150],
        "Region": ["West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Fulfillment" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 5: Shipped quantity cannot exceed picked quantity
# ------------------------------------------------

def test_shipped_quantity_cannot_exceed_picked_quantity():

    df = pd.DataFrame({
        "Order_ID": ["ORD005"],
        "Customer_ID": ["CUST1005"],
        "Product_SKU": ["SKU105"],
        "Warehouse": ["Mumbai"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [80],
        "Shipped_Quantity": [90],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [150],
        "Region": ["West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Fulfillment" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 6: Invalid date sequence must be rejected
# ------------------------------------------------

def test_invalid_date_sequence_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD006"],
        "Customer_ID": ["CUST1006"],
        "Product_SKU": ["SKU106"],
        "Warehouse": ["Delhi"],
        "Order_Date": ["2026-01-10"],
        "Order_Quantity": [100],
        "Picked_Quantity": [100],
        "Shipped_Quantity": [100],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [100],
        "Region": ["North"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Date" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 7: Delivered order must have delivery date
# ------------------------------------------------

def test_delivered_order_without_delivery_date_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD007"],
        "Customer_ID": ["CUST1007"],
        "Product_SKU": ["SKU107"],
        "Warehouse": ["Chennai"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [100],
        "Shipped_Quantity": [100],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": [None],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [100],
        "Region": ["South"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Delivery" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 8: Invalid order status must be rejected
# ------------------------------------------------

def test_invalid_order_status_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD008"],
        "Customer_ID": ["CUST1008"],
        "Product_SKU": ["SKU108"],
        "Warehouse": ["Pune"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [100],
        "Shipped_Quantity": [100],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Pending"],
        "Shipping_Cost": [100],
        "Region": ["West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Status" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 9: Negative shipping cost must be rejected
# ------------------------------------------------

def test_negative_shipping_cost_is_rejected():

    df = pd.DataFrame({
        "Order_ID": ["ORD009"],
        "Customer_ID": ["CUST1009"],
        "Product_SKU": ["SKU109"],
        "Warehouse": ["Mumbai"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [100],
        "Shipped_Quantity": [100],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [-100],
        "Region": ["West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 0
    assert len(rejected) == 1
    assert "Invalid_Cost" in rejected.iloc[0]["Rejection_Reason"]


# ------------------------------------------------
# TEST 10: Fulfilment rate must be calculated correctly
# ------------------------------------------------

def test_fulfillment_rate_is_calculated_correctly():

    df = pd.DataFrame({
        "Order_ID": ["ORD010"],
        "Customer_ID": ["CUST1010"],
        "Product_SKU": ["SKU110"],
        "Warehouse": ["Delhi"],
        "Order_Date": ["2026-01-01"],
        "Order_Quantity": [100],
        "Picked_Quantity": [80],
        "Shipped_Quantity": [75],
        "Expected_Delivery_Date": ["2026-01-05"],
        "Delivery_Date": ["2026-01-04"],
        "Order_Status": ["Delivered"],
        "Shipping_Cost": [100],
        "Region": ["North"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 1
    assert len(rejected) == 0
    assert clean.iloc[0]["Fulfillment_Rate"] == 0.75


# ------------------------------------------------
# TEST 11: Delivery delay and on-time status
# ------------------------------------------------

def test_delivery_delay_and_on_time_status_are_calculated():

    df = pd.DataFrame({
        "Order_ID": ["ORD011", "ORD012"],
        "Customer_ID": ["CUST1011", "CUST1012"],
        "Product_SKU": ["SKU101", "SKU102"],
        "Warehouse": ["Delhi", "Mumbai"],
        "Order_Date": ["2026-01-01", "2026-01-01"],
        "Order_Quantity": [100, 100],
        "Picked_Quantity": [100, 100],
        "Shipped_Quantity": [100, 100],
        "Expected_Delivery_Date": ["2026-01-05", "2026-01-05"],
        "Delivery_Date": ["2026-01-04", "2026-01-08"],
        "Order_Status": ["Delivered", "Delivered"],
        "Shipping_Cost": [100, 150],
        "Region": ["North", "West"]
    })

    clean, rejected, report = transform_data(df)

    assert len(clean) == 2
    assert len(rejected) == 0

    assert clean.iloc[0]["Delivery_Delay_Days"] == -1
    assert clean.iloc[0]["On_Time_Delivery"] == True

    assert clean.iloc[1]["Delivery_Delay_Days"] == 3
    assert clean.iloc[1]["On_Time_Delivery"] == False
