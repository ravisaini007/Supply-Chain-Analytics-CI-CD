
import pandas as pd


def transform_data(df):

    df = df.copy()

    # --------------------------------
    # 1. Remove duplicate Order IDs
    # --------------------------------

    initial_records = len(df)

    duplicate_count = int(
        df.duplicated(subset=["Order_ID"]).sum()
    )

    df = df.drop_duplicates(
        subset=["Order_ID"],
        keep="first"
    )

    # --------------------------------
    # 2. Standardize column names
    # --------------------------------

    df.columns = df.columns.str.strip()

    # Standardize text columns
    text_columns = [
        "Customer_ID",
        "Product_SKU",
        "Warehouse",
        "Order_Status",
        "Region"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # --------------------------------
    # 3. Handle missing values
    # --------------------------------

    df["Customer_ID"] = (
        df["Customer_ID"].fillna("UNKNOWN")
    )

    df["Warehouse"] = (
        df["Warehouse"].fillna("UNKNOWN")
    )

    # --------------------------------
    # 4. Convert data types
    # --------------------------------

    date_columns = [
        "Order_Date",
        "Expected_Delivery_Date",
        "Delivery_Date"
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(
            df[col], errors="coerce"
        )

    numeric_columns = [
        "Order_Quantity",
        "Picked_Quantity",
        "Shipped_Quantity",
        "Shipping_Cost"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # --------------------------------
    # 5. Validate business rules
    # --------------------------------

    issues = pd.DataFrame(
        False, index=df.index, columns=[
            "Invalid_Quantity",
            "Invalid_Fulfillment",
            "Invalid_Date",
            "Invalid_Delivery",
            "Invalid_Status",
            "Invalid_Cost"
        ]
    )

    # Negative or missing quantities
    quantity_cols = [
        "Order_Quantity",
        "Picked_Quantity",
        "Shipped_Quantity"
    ]

    issues["Invalid_Quantity"] = (
        df[quantity_cols].isna().any(axis=1)
        | df[quantity_cols].lt(0).any(axis=1)
        | df["Order_Quantity"].eq(0)
    )

    # Fulfilment quantity checks
    issues["Invalid_Fulfillment"] = (
        (df["Picked_Quantity"] > df["Order_Quantity"])
        | (df["Shipped_Quantity"] > df["Picked_Quantity"])
    ).fillna(False)

    # Date validation
    issues["Invalid_Date"] = (
        df["Order_Date"].isna()
        | df["Expected_Delivery_Date"].isna()
        | (
            df["Expected_Delivery_Date"]
            < df["Order_Date"]
        )
        | (
            df["Delivery_Date"].notna()
            & (df["Delivery_Date"] < df["Order_Date"])
        )
    )

    # Delivered orders must have delivery dates
    issues["Invalid_Delivery"] = (
        (
            df["Order_Status"].eq("Delivered")
            & df["Delivery_Date"].isna()
        )
        | (
            df["Order_Status"].ne("Delivered")
            & df["Delivery_Date"].notna()
        )
    )

    # Allowed order statuses
    allowed_statuses = [
        "Delivered",
        "Shipped",
        "Processing",
        "Cancelled"
    ]

    issues["Invalid_Status"] = (
        ~df["Order_Status"].isin(allowed_statuses)
    )

    # Shipping cost validation
    issues["Invalid_Cost"] = (
        df["Shipping_Cost"].isna()
        | (df["Shipping_Cost"] < 0)
    )

    # --------------------------------
    # 6. Separate valid and rejected data
    # --------------------------------
    issues = issues.fillna(True)
    rejected_mask = issues.any(axis=1)

    rejected = df.loc[rejected_mask].copy()
    clean = df.loc[~rejected_mask].copy()

    # Add rejection reasons
    reason_columns = issues.columns.tolist()

    rejected["Rejection_Reason"] = issues.loc[
        rejected_mask
    ].apply(
        lambda row: ", ".join(
            col for col in reason_columns if row[col]
        ),
        axis=1
    )

    # --------------------------------
    # 7. Create analytical columns
    # --------------------------------

    clean["Fulfillment_Rate"] = (
        clean["Shipped_Quantity"]
        / clean["Order_Quantity"]
    ).round(4)

    clean["Delivery_Delay_Days"] = (
        clean["Delivery_Date"]
        - clean["Expected_Delivery_Date"]
    ).dt.days

    clean["On_Time_Delivery"] = (
        clean["Delivery_Delay_Days"] <= 0
    )

    clean["Order_Month"] = (
        clean["Order_Date"].dt.to_period("M").astype(str)
    )

    # --------------------------------
    # 8. Generate quality report
    # --------------------------------

    report = {
        "initial_records": initial_records,
        "duplicate_records_removed": duplicate_count,
        "records_after_deduplication": len(df),
        "valid_records": len(clean),
        "rejected_records": len(rejected),
        "final_columns": len(clean.columns)
    }

    return clean, rejected, report
