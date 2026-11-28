-- ==============================================================================
-- Oracle SQL DDL Schema Definition
-- Project: Bank Customer Churn Analysis (HCL Data Analytics Training)
-- Target DBMS: Oracle Database 19c / 21c / 23c / Autonomous DB
-- ==============================================================================

-- Drop existing tables/views if they already exist to allow clean rerun
BEGIN
    EXECUTE IMMEDIATE 'DROP VIEW vw_churn_executive_summary';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP VIEW vw_churn_by_geography';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP VIEW vw_churn_by_age_group';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP VIEW vw_churn_by_products';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP VIEW vw_high_risk_customers';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE bank_customers_churn CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

-- ==============================================================================
-- 1. Main Bank Customers Table (Production Analytical Store)
-- Reflects the 15 standard banking columns + 1 derived AgeGroup dimension
-- ==============================================================================
CREATE TABLE bank_customers_churn (
    customer_id         NUMBER(10)          NOT NULL,
    surname             VARCHAR2(60)        NOT NULL,
    credit_score        NUMBER(5)           NOT NULL,
    geography           VARCHAR2(30)        NOT NULL,
    gender              VARCHAR2(10)        NOT NULL,
    age                 NUMBER(3)           NOT NULL,
    tenure              NUMBER(2)           NOT NULL,
    balance             NUMBER(12, 2)       DEFAULT 0.00 NOT NULL,
    num_of_products     NUMBER(2)           NOT NULL,
    has_cr_card         NUMBER(1)           DEFAULT 0 NOT NULL,
    is_active_member    NUMBER(1)           DEFAULT 1 NOT NULL,
    estimated_salary    NUMBER(12, 2)       NOT NULL,
    complain            NUMBER(1)           DEFAULT 0 NOT NULL,
    satisfaction_score  NUMBER(1)           NOT NULL,
    exited              NUMBER(1)           NOT NULL,
    age_group           VARCHAR2(20)        NOT NULL,
    
    -- Table Constraints
    CONSTRAINT pk_bank_customers PRIMARY KEY (customer_id),
    CONSTRAINT chk_credit_score CHECK (credit_score BETWEEN 300 AND 900),
    CONSTRAINT chk_age CHECK (age >= 18 AND age <= 120),
    CONSTRAINT chk_gender CHECK (gender IN ('Male', 'Female')),
    CONSTRAINT chk_geography CHECK (geography IN ('France', 'Germany', 'Spain')),
    CONSTRAINT chk_has_cr_card CHECK (has_cr_card IN (0, 1)),
    CONSTRAINT chk_is_active CHECK (is_active_member IN (0, 1)),
    CONSTRAINT chk_complain CHECK (complain IN (0, 1)),
    CONSTRAINT chk_exited CHECK (exited IN (0, 1)),
    CONSTRAINT chk_satisfaction CHECK (satisfaction_score BETWEEN 1 AND 5),
    CONSTRAINT chk_products CHECK (num_of_products BETWEEN 1 AND 10)
);

-- ==============================================================================
-- 2. Indexes for Query Performance Optimization
-- ==============================================================================
CREATE INDEX idx_cust_geography ON bank_customers_churn(geography);
CREATE INDEX idx_cust_age_group ON bank_customers_churn(age_group);
CREATE INDEX idx_cust_exited ON bank_customers_churn(exited);
CREATE INDEX idx_cust_complain ON bank_customers_churn(complain);
CREATE INDEX idx_cust_active ON bank_customers_churn(is_active_member);

COMMENT ON TABLE bank_customers_churn IS 'Bank customer profile store used for churn & customer retention analytics';
COMMENT ON COLUMN bank_customers_churn.customer_id IS 'Unique identifier for each customer';
COMMENT ON COLUMN bank_customers_churn.exited IS 'Target variable: 1 = Churned/Closed Account, 0 = Retained/Active Account';
COMMENT ON COLUMN bank_customers_churn.complain IS 'Flag: 1 = Customer lodged formal service complaint, 0 = No complaint';
