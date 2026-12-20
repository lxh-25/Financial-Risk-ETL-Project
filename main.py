import logging
from src.transform import build_wide_table
from src.load import load_wide

logging.basicConfig(
    filename="risk_etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

if __name__ == "__main__":
    wide = build_wide_table()
    load_wide(
        wide,
        "mysql+pymysql://root:123456@localhost:3306/risk_project",
        "wide_user_risk_features",
    )