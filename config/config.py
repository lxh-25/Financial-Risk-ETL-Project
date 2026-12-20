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
        # 业务明细表，无唯一键；uid+timespan 会大量重复，不能当主键
    },
    "bill_detail": {
        "path": BASE_DIR / "bill_detail_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "bill_id"] + [f"bill_f{i}" for i in range(1, 14)],
        # 业务明细表，无唯一键；uid+bill_id 会大量重复，不能当主键
    },
    "browse_history": {
        "path": BASE_DIR / "browse_history_train.txt",
        "sep": ",",
        "header": None,
        "names": ["uid", "timespan", "browse_type", "browse_count"],
        # 行为明细表，无唯一键；同 uid/timespan/type 可多次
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