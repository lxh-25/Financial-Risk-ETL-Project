import pytest


def test_all_tables_columns(samples):
    expected = {
        "user_info": 6,
        "bank_detail": 5,
        "bill_detail": 15,
        "browse_history": 4,
        "loan_time": 2,
        "overdue": 2,
    }
    for name, cols in expected.items():
        assert samples[name].shape[1] == cols, f"{name} 列数错误"


def test_uid_not_null(samples):
    for name, df in samples.items():
        assert df["uid"].isna().sum() == 0, f"{name} 有 uid 空值"


def test_user_info_uid_unique(samples):
    df = samples["user_info"]
    assert df["uid"].duplicated().sum() == 0, "user_info uid 重复"


def test_loan_time_uid_unique(samples):
    df = samples["loan_time"]
    assert df["uid"].duplicated().sum() == 0, "loan_time uid 重复"


def test_overdue_uid_unique(samples):
    df = samples["overdue"]
    assert df["uid"].duplicated().sum() == 0, "overdue uid 重复"


def test_overdue_label_values(samples):
    df = samples["overdue"]
    assert set(df["label"].dropna().unique()) <= {0, 1}


def test_bank_type_values(samples):
    df = samples["bank_detail"]
    assert set(df["type"].dropna().unique()) <= {0, 1}


def test_bank_amount_positive(samples):
    df = samples["bank_detail"]
    assert (df["amount"] < 0).sum() == 0
    assert df["amount"].max() < 1000


def test_no_orphan_uid(samples):
    user_ids = set(samples["user_info"]["uid"])
    for name in ["bank_detail", "bill_detail", "browse_history", "loan_time", "overdue"]:
        df = samples[name]
        orphan = (~df["uid"].isin(user_ids)).sum()
        assert orphan == 0, f"{name} 有 {orphan} 条孤儿 uid"


def test_browse_type_range(samples):
    df = samples["browse_history"]
    assert df["browse_type"].min() >= 1
    assert df["browse_type"].max() <= 216


def test_browse_count_non_negative(samples):
    df = samples["browse_history"]
    assert (df["browse_count"] < 0).sum() == 0


def test_loan_time_range(samples):
    df = samples["loan_time"]
    assert df["loan_time"].min() >= 5900000000
    assert df["loan_time"].max() <= 6000000000