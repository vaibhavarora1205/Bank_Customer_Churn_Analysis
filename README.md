# Bank Customer Churn Analysis

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811.svg)](https://powerbi.microsoft.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)](https://streamlit.io/)
[![Oracle SQL](https://img.shields.io/badge/Oracle_SQL-19c%2F21c-F80000.svg)](https://www.oracle.com/database/)
[![Excel](https://img.shields.io/badge/Microsoft_Excel-Validation-217346.svg)](https://www.microsoft.com/excel)

A comprehensive, end-to-end Data Analytics project designed for second-year B.Tech Computer Science & Engineering (HCL Data Analytics Training).

---

## 📌 Project Overview
- **Domain:** Retail Banking & Financial Risk Management
- **Objective:** Analyze customer churn across 5,000 retail bank customer records, identify high-attrition demographic and behavioral segments, uncover root drivers of account closures, and present actionable insights through interactive dashboards.
- **Tech Stack:** Python (Pandas, NumPy, Matplotlib, Seaborn, Plotly), Oracle SQL (19c/21c), Microsoft Excel, Microsoft Power BI Desktop, Streamlit.

---

## 📁 Repository Structure

```text
Bank-Customer-Churn-Analysis/
│
├── data/
│   ├── raw/
│   │   └── bank_customers_raw.csv         # 5,015 raw records with controlled anomalies
│   ├── clean/
│   │   └── bank_customers_clean.csv       # 5,000 clean records ready for Power BI & SQL
│   └── Data_Dictionary.xlsx               # Excel data dictionary
│
├── sql/
│   ├── 01_schema/
│   │   └── 01_create_tables.sql           # Oracle DDL tables, PKs, check constraints & indexes
│   ├── 02_data_loading/
│   │   ├── 02_insert_cleaned_data.sql     # 5,000-record batch INSERT script
│   │   └── bank_customers.ctl             # SQL*Loader high-performance control file
│   ├── 03_analytical_queries/
│   │   └── 03_churn_analysis_queries.sql  # Aggregations, GROUP BY, HAVING, Window functions
│   └── 04_views/
│       └── 04_churn_views.sql             # 5 reusable analytical & high-risk views
│
├── excel/
│   └── validation/
│       └── Bank_Churn_Segment_Validation.xlsx # Dynamic 5-tab Excel validation workbook
│
├── powerbi/
│   ├── Bank_Churn_Analysis.pbip           # Power BI Project structure
│   ├── banking_theme.json                 # Executive banking color theme
│   ├── all_dax_measures.dax               # Complete DAX formulas suite
│   ├── power_query_m_code.m               # Automated Power Query import script
│   └── Power_BI_QuickStart_Guide.md       # Step-by-step 3-page dashboard building guide
│
├── streamlit/
│   ├── app.py                             # Interactive multi-page Streamlit web application
│   └── requirements.txt                   # Streamlit dependencies
│
├── src/
│   ├── 01_generate_data.py                # Synthetic banking data generator (seed 42)
│   ├── 02_clean_data.py                   # Data cleaning, deduplication & imputation audit
│   └── 03_analysis.py                     # Segment-wise churn calculations & KPI export
│
├── notebooks/
│   └── Bank_Churn_Analysis.ipynb          # End-to-end 14-step EDA Jupyter Notebook
│
├── reports/
│   ├── charts/                            # 10 exported analytical visualization PNGs
│   ├── kpis.json                          # Core portfolio KPIs in JSON format
│   ├── analysis_summary.csv               # Segment churn breakdown table
│   ├── data_quality_log.csv               # Complete data cleaning audit log
│   └── test_results.csv                   # 11 automated unit test results
│
├── documentation/
│   ├── project_design/                    # Architecture, requirements & ER diagram
│   ├── data_and_eda/                      # Data cleaning audit & top 3 churn drivers
│   ├── sql_documentation/                 # Oracle SQL execution guide & validation report
│   ├── powerbi_documentation/             # 3-page dashboard specification & visual layout
│   ├── streamlit_documentation/           # Web application user guide
│   └── final_report/                      # Final academic report, Viva Q&A & Demo checklist
│
├── tests/
│   └── test_pipeline.py                   # Automated pipeline tests & cross-validations
└── README.md
```

---

## 📊 Core Portfolio Key Performance Indicators (KPIs)

| Metric | Value | Business Definition |
| :--- | :---: | :--- |
| **Total Customers** | **5,000** | Size of the active retail banking portfolio |
| **Retained Customers** | **3,902** | Active account holders (`78.04%`) |
| **Churned Customers** | **1,098** | Customers who closed their accounts (`21.96%`) |
| **Overall Churn Rate** | **21.96%** | Baseline annual portfolio attrition rate |
| **Retention Rate** | **78.04%** | Customer loyalty benchmark |
| **Average Customer Age** | **38.4 years** | Mean portfolio age (range: 19–85) |
| **Average Account Balance** | **€79,309.40** | Average deposit balance held per customer |
| **Average Estimated Salary** | **€106,590.98**| Mean annual gross income |
| **Average Credit Score** | **647.6** | Overall creditworthiness (range: 350–850) |

---

## 🔍 Top Three Churn Drivers & Empirical Findings

1. **Customer Service Complaints (Primary Driver):**
   - Customers lodging a formal complaint exhibit a **43.41% churn rate** vs **17.19%** for non-complaining clients (**2.5x increase in flight risk**).
2. **Geographical Vulnerability in Germany:**
   - German branch customers churn at **29.12%**, significantly higher than France (**19.88%**) and Spain (**19.32%**).
3. **The "Two-Product" Loyalty Sweet Spot:**
   - Customers utilizing exactly **2 bank products** exhibit the lowest churn rate (**15.14%**). Single-product holders churn at **26.25%**, while multi-product overload (3+ products) spikes churn to over **42%–47%**.
4. **Member Activity:**
   - Active account engagement cuts churn in half (**15.03%** for active members vs **29.00%** for inactive members).
5. **Demographic Aging:**
   - Churn doubles above age 50 (**33.9%–36.5%**), demanding targeted retirement advisory services.

---

## 🚀 Quick-Start Execution Guide

### 1. Run Data Pipeline & Automated Testing
```bash
# 1. Generate synthetic dataset
python src/01_generate_data.py

# 2. Clean data and log quality audit
python src/02_clean_data.py

# 3. Calculate KPIs and export segment summary
python src/03_analysis.py

# 4. Run automated test suite (11/11 tests pass)
python tests/test_pipeline.py
```

### 2. Launch Streamlit Web Application
```bash
pip install -r streamlit/requirements.txt
streamlit run streamlit/app.py
```
*Access at: `http://localhost:8501`*

### 3. Open Excel Validation Workbook
Navigate to [excel/validation/Bank_Churn_Segment_Validation.xlsx](file:///d:/bank_churn_anti/excel/validation/Bank_Churn_Segment_Validation.xlsx) to inspect the 5 tabs containing dynamic `=COUNTIFS` formulas and the cross-tool reconciliation matrix.

### 4. Execute Oracle SQL Scripts
Open Oracle SQL Developer and run scripts in order:
```sql
@sql/01_schema/01_create_tables.sql;
@sql/02_data_loading/02_insert_cleaned_data.sql;
@sql/04_views/04_churn_views.sql;
@sql/03_analytical_queries/03_churn_analysis_queries.sql;
```

---
