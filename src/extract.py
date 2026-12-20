import pandas as pd
from config.config import FILES


def load_table(name: str, nrows=None) -> pd.DataFrame:
    cfg = FILES[name]
    kwargs = {
        "filepath_or_buffer": cfg["path"],
        "sep": cfg["sep"],
        "header": cfg["header"],
        "nrows": nrows,
    }
    if cfg["header"] is None:
        kwargs["names"] = cfg["names"]
    return pd.read_csv(**kwargs)


def load_all(nrows=None) -> dict[str, pd.DataFrame]:
    return {name: load_table(name, nrows=nrows) for name in FILES}