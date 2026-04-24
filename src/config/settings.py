from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"
DATA_REFERENCE_DIR = PROJECT_ROOT / "data" / "reference"
WAREHOUSE_DB = PROJECT_ROOT / "warehouse.db"
LOG_DIR = PROJECT_ROOT / "logs"
REPORT_DIR = PROJECT_ROOT / "reports"
SOURCE_FILES = {
    "customers": DATA_RAW_DIR / "customers.csv",
    "accounts": DATA_RAW_DIR / "accounts.csv",
    "transactions": DATA_RAW_DIR / "transactions.csv",
    "payments": DATA_RAW_DIR / "payments.csv",
    "products": DATA_REFERENCE_DIR / "products.csv",
    "merchants": DATA_REFERENCE_DIR / "merchants.csv",
}
