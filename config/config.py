
from pathlib import Path

# Main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Dataset paths
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "European_Bank.csv"

PROCESSED_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "customers_cleaned.csv"
)

# Required dataset columns
REQUIRED_COLUMNS = [
    "CustomerId",
    "CreditScore",
    "Geography",
    "Gender",
    "Age",
    "Tenure",
    "Balance",
    "NumOfProducts",
    "HasCrCard",
    "IsActiveMember",
    "EstimatedSalary",
    "Exited"
]

TARGET_COLUMN = "Exited"
