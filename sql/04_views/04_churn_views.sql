-- ==============================================================================
-- Oracle SQL Reusable Analytical Views
-- Project: Bank Customer Churn Analysis
-- ==============================================================================

-- 1. Executive Summary View
CREATE OR REPLACE VIEW vw_churn_executive_summary AS
SELECT 
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS overall_churn_rate_pct,
    ROUND(SUM(CASE WHEN exited = 0 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS overall_retention_rate_pct,
    ROUND(AVG(age), 1) AS avg_customer_age,
    ROUND(AVG(balance), 2) AS avg_account_balance,
    ROUND(AVG(estimated_salary), 2) AS avg_salary,
    ROUND(AVG(credit_score), 1) AS avg_credit_score
FROM bank_customers_churn;

-- 2. Geography Breakdown View
CREATE OR REPLACE VIEW vw_churn_by_geography AS
SELECT 
    geography,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct,
    ROUND(AVG(balance), 2) AS avg_balance
FROM bank_customers_churn
GROUP BY geography;

-- 3. Age Group Breakdown View
CREATE OR REPLACE VIEW vw_churn_by_age_group AS
SELECT 
    age_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct,
    ROUND(AVG(balance), 2) AS avg_balance
FROM bank_customers_churn
GROUP BY age_group;

-- 4. Product Holding Breakdown View
CREATE OR REPLACE VIEW vw_churn_by_products AS
SELECT 
    num_of_products,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN exited = 1 THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN exited = 0 THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(SUM(CASE WHEN exited = 1 THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM bank_customers_churn
GROUP BY num_of_products;

-- 5. High-Risk Customer Watchlist View
-- Flags currently retained customers who possess multiple churn risk markers:
-- (e.g. Inactive + Lodged Complaint OR Senior Age + Inactive)
CREATE OR REPLACE VIEW vw_high_risk_customers AS
SELECT 
    customer_id,
    surname,
    geography,
    gender,
    age,
    age_group,
    balance,
    num_of_products,
    is_active_member,
    complain,
    satisfaction_score,
    credit_score
FROM bank_customers_churn
WHERE exited = 0
  AND (
      (complain = 1 AND is_active_member = 0)
      OR (num_of_products >= 3)
      OR (age > 50 AND is_active_member = 0)
  );

COMMENT ON VIEW vw_churn_executive_summary IS 'Real-time high-level portfolio retention KPIs';
COMMENT ON VIEW vw_high_risk_customers IS 'Intervention target list of active bank customers at immediate risk of churning';
