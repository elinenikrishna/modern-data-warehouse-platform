def load_dataframe(conn, df, table, if_exists="append"):
    df.to_sql(table, conn, if_exists=if_exists, index=False)
def load_dimensions(conn):
    conn.executescript('''
    INSERT OR IGNORE INTO dim_customer (customer_id, full_name, email, state, signup_date, customer_segment) SELECT customer_id, first_name || ' ' || last_name, email, state, signup_date, customer_segment FROM stg_customers;
    INSERT OR IGNORE INTO dim_account (account_id, customer_id, account_type, open_date, account_status) SELECT account_id, customer_id, account_type, open_date, account_status FROM stg_accounts;
    INSERT OR IGNORE INTO dim_product (product_id, product_name, product_category) SELECT product_id, product_name, product_category FROM stg_products;
    INSERT OR IGNORE INTO dim_merchant (merchant_id, merchant_name, merchant_category, state) SELECT merchant_id, merchant_name, merchant_category, state FROM stg_merchants;
    '''); conn.commit()
def load_fact_transactions(conn):
    conn.executescript('''
    INSERT OR IGNORE INTO fact_transaction (transaction_id,date_key,customer_key,account_key,merchant_key,product_key,transaction_ts,transaction_amount,transaction_status,channel,risk_score,batch_id)
    SELECT t.transaction_id, CAST(strftime('%Y%m%d', t.transaction_ts) AS INTEGER), dc.customer_key, da.account_key, dm.merchant_key, dp.product_key, t.transaction_ts, t.transaction_amount, t.transaction_status, t.channel, t.risk_score, t.batch_id
    FROM stg_transactions t JOIN dim_account da ON t.account_id=da.account_id JOIN dim_customer dc ON da.customer_id=dc.customer_id JOIN dim_merchant dm ON t.merchant_id=dm.merchant_id JOIN dim_product dp ON t.product_id=dp.product_id;
    '''); conn.commit()
def load_fact_payments(conn):
    conn.executescript('''
    INSERT OR IGNORE INTO fact_payment (payment_id, transaction_id, date_key, payment_amount, payment_status, payment_method, batch_id)
    SELECT payment_id, transaction_id, CAST(strftime('%Y%m%d', payment_ts) AS INTEGER), payment_amount, payment_status, payment_method, batch_id FROM stg_payments;
    '''); conn.commit()
def load_customer_activity(conn, batch_id):
    conn.execute("DELETE FROM fact_customer_activity WHERE batch_id=?", (batch_id,))
    conn.executescript(f'''
    INSERT INTO fact_customer_activity (date_key,customer_key,account_count,transaction_count,approved_transaction_count,total_transaction_amount,avg_risk_score,batch_id)
    SELECT date_key, customer_key, COUNT(DISTINCT account_key), COUNT(*), SUM(CASE WHEN transaction_status='APPROVED' THEN 1 ELSE 0 END), SUM(transaction_amount), AVG(risk_score), '{batch_id}' FROM fact_transaction GROUP BY date_key, customer_key;
    '''); conn.commit()
