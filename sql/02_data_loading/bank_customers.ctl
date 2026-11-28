OPTIONS (SKIP=1, ERRORS=50)
LOAD DATA
INFILE 'bank_customers_clean.csv'
INTO TABLE bank_customers_churn
TRUNCATE
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    customer_id,
    surname,
    credit_score,
    geography,
    gender,
    age,
    tenure,
    balance,
    num_of_products,
    has_cr_card,
    is_active_member,
    estimated_salary,
    complain,
    satisfaction_score,
    exited,
    age_group
)
