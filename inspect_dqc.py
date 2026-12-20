from src.extract import load_all
from config.config import FILES

dfs = load_all()

print("=== SHAPE / DTypes / Null ===")
for name, df in dfs.items():
    print("=" * 60)
    print(name, df.shape)
    print(df.dtypes.to_string())
    print("空值统计:")
    print(df.isna().sum().to_string())

print("\n=== uid 空值 ===")
for name, df in dfs.items():
    print(name, int(df["uid"].isna().sum()))

print("\n=== 主键重复 ===")
for name, cfg in FILES.items():
    df = dfs[name]
    key = cfg["key"]
    print(name, "key=", key, "duplicated=", int(df.duplicated(subset=key).sum()))

user_ids = set(dfs["user_info"]["uid"])

print("\n=== 孤儿 uid（不在 user_info） ===")
for name in ["bank_detail", "bill_detail", "browse_history", "loan_time", "overdue"]:
    df = dfs[name]
    orphan = ~df["uid"].isin(user_ids)
    print(name, int(orphan.sum()))

print("\n=== 值域 ===")
print("overdue label 唯一值:", sorted(dfs["overdue"]["label"].dropna().unique())[:10])
print("bank type 唯一值:", sorted(dfs["bank_detail"]["type"].dropna().unique())[:20])
print("bank amount min/max:", dfs["bank_detail"]["amount"].min(), dfs["bank_detail"]["amount"].max())
print("bank amount<0:", int((dfs["bank_detail"]["amount"] < 0).sum()))
print("browse_type 唯一值:", sorted(dfs["browse_history"]["browse_type"].dropna().unique())[:20])
print("loan_time min/max:", dfs["loan_time"]["loan_time"].min(), dfs["loan_time"]["loan_time"].max())
print("bill uid 唯一数:", dfs["bill_detail"]["uid"].nunique())
print("bill_id duplicated:", int(dfs["bill_detail"].duplicated(subset=["uid", "bill_id"]).sum()))