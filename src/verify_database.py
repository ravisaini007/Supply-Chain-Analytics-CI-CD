
from sqlalchemy import text
from .database import engine

with engine.connect() as connection:

    result = connection.execute(
        text("SELECT COUNT(*) FROM supply_chain_orders")
    )

    total_records = result.scalar()

    print("Total records in database:", total_records)
