import pandas as pd
from config.config import FILES

cfg = FILES["browse_history"]

min_v = None
max_v = None
unique_vals = set()

for chunk in pd.read_csv(
    cfg["path"],
    sep=cfg["sep"],
    header=cfg["header"],
    names=cfg["names"],
    usecols=["browse_type"],
    chunksize=1_000_000,
):
    s = chunk["browse_type"]

    cmin = s.min()
    cmax = s.max()

    min_v = cmin if min_v is None else min(min_v, cmin)
    max_v = cmax if max_v is None else max(max_v, cmax)

    unique_vals.update(s.unique().tolist())

print("min:", min_v)
print("max:", max_v)
print("unique count:", len(unique_vals))
print("unique sample:", sorted(unique_vals)[:50])
print("unique tail:", sorted(unique_vals)[-20:])