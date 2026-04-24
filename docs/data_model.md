# Data Model

## Dimensions
- dim_customer
- dim_account
- dim_product
- dim_merchant
- dim_date

## Facts
- fact_transaction
- fact_payment
- fact_customer_activity

## Grain
- fact_transaction: one row per transaction
- fact_payment: one row per payment
- fact_customer_activity: one row per customer per day
