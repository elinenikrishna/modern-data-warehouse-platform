import uuid
from datetime import datetime
from src.config.settings import WAREHOUSE_DB, PROJECT_ROOT
from src.utils.db import get_connection, execute_script
from src.utils.logger import get_logger
from src.etl.ingest import read_source, standardize_columns
from src.etl.transform import clean_customers, clean_accounts, clean_transactions, clean_payments, build_date_dimension
from src.etl.load import load_dataframe, load_dimensions, load_fact_transactions, load_fact_payments, load_customer_activity
logger = get_logger(__name__)
def run():
    batch_id=str(uuid.uuid4()); started_at=datetime.utcnow().isoformat(); logger.info("Starting pipeline batch_id=%s", batch_id)
    conn=get_connection(WAREHOUSE_DB); execute_script(conn, PROJECT_ROOT/'sql'/'ddl'/'001_create_schema.sql')
    conn.execute("INSERT INTO audit_pipeline_run (run_id,pipeline_name,status,started_at) VALUES (?,?,?,?)", (batch_id,'modern_data_warehouse_platform','RUNNING',started_at)); conn.commit()
    customers=clean_customers(standardize_columns(read_source('customers')), batch_id); accounts=clean_accounts(standardize_columns(read_source('accounts')), batch_id); transactions=clean_transactions(standardize_columns(read_source('transactions')), batch_id); payments=clean_payments(standardize_columns(read_source('payments')), batch_id); products=standardize_columns(read_source('products')); merchants=standardize_columns(read_source('merchants')); dates=build_date_dimension(transactions,payments)
    for df,table in [(customers,'stg_customers'),(accounts,'stg_accounts'),(transactions,'stg_transactions'),(payments,'stg_payments'),(products,'stg_products'),(merchants,'stg_merchants'),(dates,'dim_date')]: load_dataframe(conn, df, table)
    load_dimensions(conn); load_fact_transactions(conn); load_fact_payments(conn); load_customer_activity(conn,batch_id)
    source_count=len(customers)+len(accounts)+len(transactions)+len(payments)
    conn.execute("UPDATE audit_pipeline_run SET status=?, completed_at=?, source_record_count=?, rejected_record_count=?, notes=? WHERE run_id=?", ('SUCCESS', datetime.utcnow().isoformat(), source_count, 0, 'Pipeline completed successfully', batch_id)); conn.commit(); conn.close()
    logger.info("Pipeline completed batch_id=%s", batch_id)
if __name__ == '__main__': run()
