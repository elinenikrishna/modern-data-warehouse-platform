import pandas as pd
VALID_TRANSACTION_STATUSES = {"APPROVED", "DECLINED", "PENDING", "REVERSED"}
VALID_PAYMENT_STATUSES = {"SUCCESS", "FAILED", "PENDING"}
def clean_customers(df, batch_id):
    df=df.copy(); df["email"]=df["email"].str.lower().str.strip(); df["state"]=df["state"].str.upper().str.strip(); df["customer_segment"]=df["customer_segment"].str.upper().str.strip(); df["batch_id"]=batch_id; return df.drop_duplicates(subset=["customer_id"])
def clean_accounts(df, batch_id):
    df=df.copy(); df["account_type"]=df["account_type"].str.upper().str.strip(); df["account_status"]=df["account_status"].str.upper().str.strip(); df["batch_id"]=batch_id; return df.drop_duplicates(subset=["account_id"])
def clean_transactions(df, batch_id):
    df=df.copy(); df["transaction_status"]=df["transaction_status"].str.upper().str.strip(); df["channel"]=df["channel"].str.upper().str.strip(); df["transaction_amount"]=pd.to_numeric(df["transaction_amount"], errors="coerce").fillna(0); df["risk_score"]=pd.to_numeric(df["risk_score"], errors="coerce").fillna(0); df.loc[~df["transaction_status"].isin(VALID_TRANSACTION_STATUSES), "transaction_status"]="PENDING"; df["batch_id"]=batch_id; return df.drop_duplicates(subset=["transaction_id"])
def clean_payments(df, batch_id):
    df=df.copy(); df["payment_status"]=df["payment_status"].str.upper().str.strip(); df["payment_method"]=df["payment_method"].str.upper().str.strip(); df["payment_amount"]=pd.to_numeric(df["payment_amount"], errors="coerce").fillna(0); df.loc[~df["payment_status"].isin(VALID_PAYMENT_STATUSES), "payment_status"]="PENDING"; df["batch_id"]=batch_id; return df.drop_duplicates(subset=["payment_id"])
def build_date_dimension(transactions, payments):
    tx_dates = pd.to_datetime(transactions["transaction_ts"]).dt.date
    pay_dates = pd.to_datetime(payments["payment_ts"]).dt.date
    rows=[]
    for d in sorted(set(tx_dates).union(set(pay_dates))):
        dt=pd.Timestamp(d)
        rows.append({"date_key":int(dt.strftime("%Y%m%d")),"full_date":dt.strftime("%Y-%m-%d"),"year":dt.year,"month":dt.month,"day":dt.day,"quarter":int((dt.month-1)/3)+1,"month_name":dt.strftime("%B")})
    return pd.DataFrame(rows)
