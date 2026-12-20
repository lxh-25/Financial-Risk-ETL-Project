from sqlalchemy import create_engine
import logging

def load_wide(wide, db_url, table_name="wide_user_risk_features"):
    engine = create_engine(db_url)
    logging.info("开始写入宽表 %s，行数=%d", table_name, len(wide))
    wide.to_sql(table_name, con=engine, if_exists="replace", index=False)
    logging.info("宽表写入完成")