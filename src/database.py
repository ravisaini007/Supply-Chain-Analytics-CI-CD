from pathlib import Path
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent

DB_DIR = BASE_DIR / "database"
DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "supply_chain.db"

engine = create_engine(f"sqlite:///{DB_PATH}")

print("Database engine configured successfully!")