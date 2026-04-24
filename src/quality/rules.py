QUALITY_RULES = [
 {"rule_name":"transactions_without_accounts","sql":"SELECT COUNT(*) FROM stg_transactions t LEFT JOIN stg_accounts a ON t.account_id=a.account_id WHERE a.account_id IS NULL","severity":"HIGH"},
 {"rule_name":"negative_transaction_amounts","sql":"SELECT COUNT(*) FROM stg_transactions WHERE transaction_amount < 0","severity":"HIGH"},
 {"rule_name":"payments_without_transactions","sql":"SELECT COUNT(*) FROM stg_payments p LEFT JOIN stg_transactions t ON p.transaction_id=t.transaction_id WHERE t.transaction_id IS NULL","severity":"MEDIUM"},
 {"rule_name":"high_risk_approved_transactions","sql":"SELECT COUNT(*) FROM stg_transactions WHERE transaction_status='APPROVED' AND risk_score >= 90","severity":"MEDIUM"}
]
