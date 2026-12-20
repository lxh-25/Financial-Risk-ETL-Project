from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

FILES = {
    "user_info": {
        "path": BASE_DIR / "user_info_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "f1", "f2", "f3", "f4", "f5"],
        "key": ["uid"],
    },
    "bank_detail": {
        "path": BASE_DIR / "bank_detail_train.txt",
        "sep": ",",
        "header": 0,
        "key": ["uid", "timespan"],
    },
    "bill_detail": {
        "path": BASE_DIR / "bill_detail_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "bill_id"] + [f"bill_f{i}" for i in range(1, 14)],
        "key": ["uid", "bill_id"],
    },
    "browse_history": {
        "path": BASE_DIR / "browse_history_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "timespan", "browse_type", "browse_count"],
        "key": ["uid", "timespan", "browse_type"],
    },
    "loan_time": {
        "path": BASE_DIR / "loan_time_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "loan_time"],
        "key": ["uid"],
    },
    "overdue": {
        "path": BASE_DIR / "overdue_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "label"],
        "key": ["uid"],
    },
}