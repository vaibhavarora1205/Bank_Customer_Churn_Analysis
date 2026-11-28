# Project Architecture, Design & Requirements Specification
**Project:** Bank Customer Churn Analysis  
**Curriculum:** Second-Year B.Tech CSE — HCL Data Analytics Training  
**Domain:** Retail Banking & Financial Risk Management  

---

## 1. Problem Statement & Business Background
Customer churn (the loss of clients to competing financial institutions) is one of the costliest operational problems for commercial banks. Acquiring a new customer in retail banking typically costs **5 to 7 times more** than retaining an existing account holder.

The primary objective of this project is to analyze historical customer profiles, understand behavioural and demographic churn patterns, identify the top operational drivers behind account closures, and equip decision-makers with interactive dashboards and analytical data stores.

---

## 2. Project Scope & Objectives
1. **Scope:** Analyze a portfolio of 5,000 retail bank customers across France, Germany, and Spain over a multi-year tenure window.
2. **Deliverables:**
   - Reproducible synthetic dataset generation with controlled anomalies.
   - Robust Python data cleaning pipeline and audit logging.
   - Comprehensive exploratory data analysis (EDA) in Jupyter Notebook.
   - Full Oracle SQL schema, data loading pipeline, analytical query suite, and reusable views.
   - Independent multi-tab Excel validation workbook using dynamic formulas.
   - Interactive 3-page Power BI executive reporting suite.
   - Self-service Python Streamlit web application with real-time interactive slicing.
   - Academic and technical project documentation for submission.

---

## 3. Functional & Non-Functional Requirements

### Functional Requirements
- **FR-01 (Data Generation):** Script must produce reproducible synthetic records with logically correlated churn probabilities (random seed `42`).
- **FR-02 (Data Cleaning):** Remove duplicates, standardize text formatting/casing, treat invalid ranges (Age, Credit Score), and impute missing values using median statistics.
- **FR-03 (SQL Database):** DDL scripts must define strict primary keys, check constraints, and performance indexes for Oracle Database 19c+.
- **FR-04 (Analytical Reconciliation):** Portfolio KPIs (Total Customers, Churned, Retained, Churn Rate) must match 100% across Python, SQL, Excel, and Power BI.
- **FR-05 (Multi-page Dashboards):** Power BI and Streamlit must provide 3 structured pages: Executive Overview, Customer Segmentation, and Churn Deep-Dive.

### Non-Functional Requirements
- **NFR-01 (Maintainability):** Modular folder hierarchy separating data, scripts, notebooks, SQL, Excel, and documentation.
- **NFR-02 (Beginner-Friendly Clarity):** Clean, highly readable code with self-explanatory comments suitable for 2nd-year B.Tech CSE students.
- **NFR-03 (Performance):** SQL queries optimized using indexes; Streamlit cached using `@st.cache_data`.

---

## 4. End-to-End System Architecture

```text
[Synthetic Generator (seed 42)] 
              │
              ▼
   [data/raw/bank_customers_raw.csv]
              │
              ▼ (Python / Pandas Cleaning Pipeline)
   [data/clean/bank_customers_clean.csv]
              │
    ┌─────────┼──────────────────────────┬─────────────────────────┐
    ▼         ▼                          ▼                         ▼
[EDA / Python] [Oracle SQL Store]   [Excel Validation]      [Visual Dashboards]
- Jupyter NB   - DDL Tables         - 5-tab Workbook        - Power BI (3 Pages)
- Matplotlib   - Data Loader (CTL)  - Dynamic COUNTIFS      - Streamlit App
- Seaborn      - Analytical Queries - Cross-tool Matrix     - Interactive Filters
- kpis.json    - Reusable Views
```

---

## 5. Relational Database Design & Entity Model

The analytical data store is anchored by the primary customer entity:

```text
===================================================================
                       BANK_CUSTOMERS_CHURN
===================================================================
* customer_id         NUMBER(10)       [PK] Unique Customer ID
  surname             VARCHAR2(60)     Customer Family Name
  credit_score        NUMBER(5)        Credit Score (350-850)
  geography           VARCHAR2(30)     Country (France, Germany, Spain)
  gender              VARCHAR2(10)     Gender (Male, Female)
  age                 NUMBER(3)        Customer Age (18-120)
  tenure              NUMBER(2)        Years with Bank (0-10)
  balance             NUMBER(12, 2)    Account Balance (€)
  num_of_products     NUMBER(2)        Bank Products Count (1-4)
  has_cr_card         NUMBER(1)        Credit Card Flag (0/1)
  is_active_member    NUMBER(1)        Active Member Flag (0/1)
  estimated_salary    NUMBER(12, 2)    Annual Gross Salary (€)
  complain            NUMBER(1)        Formal Complaint Filed (0/1)
  satisfaction_score  NUMBER(1)        Survey Rating (1-5)
  exited              NUMBER(1)        Target: Churn (1) / Retain (0)
  age_group           VARCHAR2(20)     Derived Life Bracket
===================================================================
Indexes:
- idx_cust_geography   ON (geography)
- idx_cust_age_group   ON (age_group)
- idx_cust_exited      ON (exited)
- idx_cust_complain    ON (complain)
- idx_cust_active      ON (is_active_member)
```
