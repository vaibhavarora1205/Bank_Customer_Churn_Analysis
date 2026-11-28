-- ==============================================================================
-- Oracle SQL Analytical Queries Suite
-- Project: Bank Customer Churn Analysis
-- Covers: Aggregations, GROUP BY, HAVING, CASE, Subqueries, Joins, Window Functions
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- 1. OVERALL PORTFOLIO KPIs
-- ------------------------------------------------------------------------------
SELECT 
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS overall_churn_rate_pct,
    ROUND(SUM(CASE WHEN exited = 0 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS overall_retention_rate_pct,
    ROUND(AVG(age), 1) AS avg_customer_age,
    ROUND(AVG(balance), 2) AS avg_account_balance,
    ROUND(AVG(estimated_salary), 2) AS avg_estimated_salary,
    ROUND(AVG(credit_score), 1) AS avg_credit_score
FROM bank_customers_churn;

-- ------------------------------------------------------------------------------
-- 2. CHURN ANALYSIS BY GEOGRAPHIC REGION
-- ------------------------------------------------------------------------------
SELECT 
    geography,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct,
    ROUND(AVG(balance), 2) AS avg_balance,
    ROUND(AVG(credit_score), 1) AS avg_credit_score
FROM bank_customers_churn
GROUP BY geography
ORDER BY churn_rate_pct DESC;

-- ------------------------------------------------------------------------------
-- 3. CHURN ANALYSIS BY AGE GROUP
-- ------------------------------------------------------------------------------
SELECT 
    age_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct,
    ROUND(AVG(balance), 2) AS avg_balance
FROM bank_customers_churn
GROUP BY age_group
ORDER BY 
    CASE age_group
        WHEN 'Below 30' THEN 1
        WHEN '30-40' THEN 2
        WHEN '41-50' THEN 3
        WHEN '51-60' THEN 4
        WHEN 'Above 60' THEN 5
        ELSE 6
    END;

-- ------------------------------------------------------------------------------
-- 4. CHURN ANALYSIS BY GENDER
-- ------------------------------------------------------------------------------
SELECT 
    gender,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY gender
ORDER BY churn_rate_pct DESC;

-- ------------------------------------------------------------------------------
-- 5. CHURN ANALYSIS BY NUMBER OF BANK PRODUCTS
-- ------------------------------------------------------------------------------
SELECT 
    num_of_products,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct,
    ROUND(AVG(balance), 2) AS avg_balance
FROM bank_customers_churn
GROUP BY num_of_products
ORDER BY num_of_products ASC;

-- ------------------------------------------------------------------------------
-- 6. CHURN ANALYSIS BY MEMBER ACTIVITY STATUS
-- ------------------------------------------------------------------------------
SELECT 
    CASE WHEN is_active_member = 1 THEN 'Active Member' ELSE 'Inactive Member' END AS activity_status,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY is_active_member
ORDER BY churn_rate_pct DESC;

-- ------------------------------------------------------------------------------
-- 7. CHURN ANALYSIS BY CUSTOMER SERVICE COMPLAINTS (CRITICAL FACTOR)
-- ------------------------------------------------------------------------------
SELECT 
    CASE WHEN complain = 1 THEN 'Complaint Filed' ELSE 'No Complaint' END AS complaint_status,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY complain
ORDER BY churn_rate_pct DESC;

-- ------------------------------------------------------------------------------
-- 8. CHURN ANALYSIS BY SATISFACTION SCORE
-- ------------------------------------------------------------------------------
SELECT 
    satisfaction_score,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY satisfaction_score
ORDER BY satisfaction_score ASC;

-- ------------------------------------------------------------------------------
-- 9. ZERO-BALANCE CUSTOMERS VS POSITIVE-BALANCE CUSTOMERS (DATA AUDIT QUERY)
-- ------------------------------------------------------------------------------
SELECT 
    CASE WHEN balance = 0 THEN 'Zero Balance (€0)' ELSE 'Positive Balance (>€0)' END AS balance_segment,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM bank_customers_churn), 2) AS portfolio_share_pct,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY CASE WHEN balance = 0 THEN 'Zero Balance (€0)' ELSE 'Positive Balance (>€0)' END;

-- ------------------------------------------------------------------------------
-- 10. ADVANCED ANALYTICAL / WINDOW FUNCTIONS (PERCENTILE & RANKING)
-- Ranks customers by account balance within each country
-- ------------------------------------------------------------------------------
SELECT 
    customer_id,
    surname,
    geography,
    balance,
    DENSE_RANK() OVER (PARTITION BY geography ORDER BY balance DESC) AS regional_balance_rank,
    ROUND(PERCENT_RANK() OVER (PARTITION BY geography ORDER BY balance), 4) * 100 AS balance_percentile,
    exited
FROM bank_customers_churn
WHERE balance > 0
FETCH FIRST 20 ROWS ONLY;

-- ------------------------------------------------------------------------------
-- 11. SUBQUERY & HAVING CLAUSE: IDENTIFY HIGH-RISK VULNERABLE SEGMENTS
-- Finds demographic segments having higher than 30% churn rate
-- ------------------------------------------------------------------------------
SELECT 
    geography,
    age_group,
    COUNT(*) AS segment_size,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY geography, age_group
HAVING ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) >= 30.0
ORDER BY churn_rate_pct DESC;
