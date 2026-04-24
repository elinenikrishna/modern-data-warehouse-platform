import pandas as pd
from src.etl.transform import clean_transactions
def test_clean_transactions_standardizes_status():
    df=pd.DataFrame({'transaction_id':['T1'],'account_id':['A1'],'merchant_id':['M1'],'product_id':['P1'],'transaction_ts':['2025-01-01 10:00:00'],'transaction_amount':['100.50'],'transaction_status':['approved'],'channel':['web'],'risk_score':['20']})
    cleaned=clean_transactions(df,'batch-1')
    assert cleaned.loc[0,'transaction_status']=='APPROVED'
    assert cleaned.loc[0,'channel']=='WEB'
    assert cleaned.loc[0,'transaction_amount']==100.50
