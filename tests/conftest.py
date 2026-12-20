import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.extract import load_table


@pytest.fixture(scope="session")
def samples():
    names = [
        "bank_detail",
        "bill_detail",
        "browse_history",
        "loan_time",
        "overdue",
    ]
    tables = {
        "user_info": load_table("user_info"),  # 全量，仅5.5万行
    }
    for name in names:
        tables[name] = load_table(name, nrows=50000)
    return tables