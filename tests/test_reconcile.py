import pytest
import pandas as pd
from config.config import FILES
from src.extract import load_table
from src.transform import build_wide_table


@pytest.fixture(scope="session")
def wide():
    return build_wide_table()


def test_wide_bank_amount_reconcile(wide):
    bank = load_table("bank_detail")
    detail_total = bank["amount"].sum()
    wide_total = wide["bank_amount_sum"].sum()
    assert wide_total == pytest.approx(detail_total, rel=1e-6), (
        f"宽表银行金额汇总 {wide_total} != 明细汇总 {detail_total}"
    )


def test_wide_bank_txn_count_reconcile(wide):
    bank = load_table("bank_detail")
    detail_count = len(bank)
    wide_count = int(wide["bank_txn_count"].sum())
    assert wide_count == detail_count, (
        f"宽表银行流水条数 {wide_count} != 明细条数 {detail_count}"
    )


def test_wide_browse_count_reconcile(wide):
    cfg = FILES["browse_history"]
    total = 0
    for chunk in pd.read_csv(
        cfg["path"],
        sep=cfg["sep"],
        header=cfg["header"],
        names=cfg["names"],
        usecols=["browse_count"],
        chunksize=1_000_000,
    ):
        total += chunk["browse_count"].sum()
    wide_total = wide["browse_count_sum"].sum()
    assert wide_total == pytest.approx(total, rel=1e-6), (
        f"宽表浏览总次数 {wide_total} != 明细汇总 {total}"
    )