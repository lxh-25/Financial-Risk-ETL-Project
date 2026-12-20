import pandas as pd
from config.config import FILES
from src.extract import load_table


def build_bank_agg(chunksize=1_000_000):
    cfg = FILES["bank_detail"]
    parts = []
    for chunk in pd.read_csv(
        cfg["path"], sep=cfg["sep"], header=cfg["header"], chunksize=chunksize
    ):
        g = chunk.groupby("uid").agg(
            bank_txn_count=("uid", "count"),
            bank_amount_sum=("amount", "sum"),
            bank_amount_avg=("amount", "mean"),
            bank_type1_count=("type", lambda s: (s == 1).sum()),
        ).reset_index()
        parts.append(g)
    df = pd.concat(parts, ignore_index=True)
    return df.groupby("uid").agg(
        bank_txn_count=("bank_txn_count", "sum"),
        bank_amount_sum=("bank_amount_sum", "sum"),
        bank_amount_avg=("bank_amount_avg", "mean"),
        bank_type1_count=("bank_type1_count", "sum"),
    ).reset_index()


def build_bill_agg(chunksize=1_000_000):
    cfg = FILES["bill_detail"]
    parts = []
    for chunk in pd.read_csv(
        cfg["path"], sep=cfg["sep"], header=cfg["header"],
        names=cfg["names"], chunksize=chunksize
    ):
        g = chunk.groupby("uid").agg(
            bill_count=("uid", "count"),
            bill_f2_sum=("bill_f2", "sum"),
        ).reset_index()
        parts.append(g)
    df = pd.concat(parts, ignore_index=True)
    return df.groupby("uid").agg(
        bill_count=("bill_count", "sum"),
        bill_f2_sum=("bill_f2_sum", "sum"),
    ).reset_index()


def build_browse_agg(chunksize=1_000_000):
    cfg = FILES["browse_history"]
    parts = []
    for chunk in pd.read_csv(
        cfg["path"], sep=cfg["sep"], header=cfg["header"],
        names=cfg["names"], usecols=["uid", "browse_count", "browse_type"],
        chunksize=chunksize
    ):
        g = chunk.groupby("uid").agg(
            browse_count_sum=("browse_count", "sum"),
        ).reset_index()
        parts.append(g)
    df = pd.concat(parts, ignore_index=True)
    return df.groupby("uid").agg(
        browse_count_sum=("browse_count_sum", "sum"),
    ).reset_index()


def build_wide_table():
    user = load_table("user_info")
    loan = load_table("loan_time")
    overdue = load_table("overdue")

    bank = build_bank_agg()
    bill = build_bill_agg()
    browse = build_browse_agg()

    wide = user.merge(loan, on="uid", how="left")
    wide = wide.merge(overdue, on="uid", how="left")
    wide = wide.merge(bank, on="uid", how="left")
    wide = wide.merge(bill, on="uid", how="left")
    wide = wide.merge(browse, on="uid", how="left")

    fill_cols = [
        "bank_txn_count", "bank_amount_sum", "bank_amount_avg", "bank_type1_count",
        "bill_count", "bill_f2_sum",
        "browse_count_sum",
    ]
    for col in fill_cols:
        wide[col] = wide[col].fillna(0)

    return wide