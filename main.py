import logging
import os
from src.transform import build_wide_table
from src.load import load_wide

logging.basicConfig(
    filename="risk_etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

DB_URL = os.getenv(
    "RISK_DB_URL",
    "mysql+pymysql://root:你的密码@localhost:3306/risk_project",
)

if __name__ == "__main__":
    wide = build_wide_table()
    load_wide(
        wide,
        DB_URL,
        "wide_user_risk_features",
    )