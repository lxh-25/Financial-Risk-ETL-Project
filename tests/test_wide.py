import pytest
from src.transform import build_wide_table


@pytest.fixture(scope="session")
def wide():
    return build_wide_table()


def test_wide_uid_unique(wide):
    assert wide["uid"].duplicated().sum() == 0


def test_wide_row_count(wide):
    assert len(wide) == 55596


def test_wide_label_values(wide):
    assert set(wide["label"].dropna().unique()) <= {0, 1}


def test_wide_no_negative_bank_sum(wide):
    assert (wide["bank_amount_sum"] < 0).sum() == 0


def test_wide_no_null_aggregate_cols(wide):
    cols = [
        "bank_txn_count", "bank_amount_sum", "bank_amount_avg", "bank_type1_count",
        "bill_count", "bill_f2_sum", "browse_count_sum"
    ]
    assert wide[cols].isna().sum().sum() == 0