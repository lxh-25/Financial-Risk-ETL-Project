# Financial Risk ETL & Data Quality Testing

## 项目简介
基于 Python、Pandas、Pytest 与 MySQL 的金融风控多表 ETL 与数据质量测试项目。处理 6 张风控数据表，最大表 22,919,547 行，完成数据探查、DQC 测试、源表-宽表对账、用户级宽表聚合与 MySQL 入库验证。

## 数据规模
- user_info: 55,596 行
- bank_detail: 6,070,197 行
- bill_detail: 2,338,118 行
- browse_history: 22,919,547 行
- loan_time: 55,596 行
- overdue: 55,596 行

## 技术栈
- Python 3.12
- Pandas
- Pytest
- MySQL
- SQLAlchemy + PyMySQL
- Logging

## 目录结构
```text
Financial-Risk-ETL-Project/
├── config/
│   └── config.py
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
├── tests/
│   ├── conftest.py
│   ├── test_dqc.py
│   ├── test_wide.py
│   └── test_reconcile.py
├── result/
├── main.py
├── requirements.txt
└── README.mds