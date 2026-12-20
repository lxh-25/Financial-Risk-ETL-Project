import pandas as pd

files = {
    'user_info_train.txt': None,
    'bank_detail_train.txt': 0,      # 有表头
    'bill_detail_train.txt': None,
    'browse_history_train.txt': None,
    'loan_time_train.txt': None,
    'overdue_train.txt': None,
}

for f, header in files.items():
    print('='*60)
    print(f)
    try:
        df = pd.read_csv(f, sep=',', header=header, nrows=5)
        print('shape(前5行):', df.shape)
        print('列名:', list(df.columns))
        print(df.head(2).to_string())
    except Exception as e:
        print('读取失败:', e)