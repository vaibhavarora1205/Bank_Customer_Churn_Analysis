# Final Project Report: Bank Customer Churn Analysis
**Candidate / Student:** B.Tech Computer Science & Engineering (2nd Year)  
**Program:** HCL Data Analytics Training  
**Submission Date:** November 2026  

---

## Executive Summary
This project presents an empirical investigation into customer attrition across a retail banking portfolio of 5,000 customers. Utilizing Python, Oracle SQL, Microsoft Excel, Microsoft Power BI, and Streamlit, the analysis reveals that **21.96%** of customers churned (1,098 accounts closed vs. 3,902 retained accounts). 

Customer complaints represent the single strongest attrition risk factor (churn rate of **43.41%**), followed by regional flight risk in Germany (**29.12%**), demographic aging beyond age 50 (**>33%**), and sub-optimal product bundling (single-product holders churn at **26.25%** vs. **15.14%** for two-product holders).

---

## Table of Contents
1. Introduction & Problem Statement
2. Methodology & Multi-Tool Architecture
3. Synthetic Data Generation & Data Cleaning Quality Audit
4. Exploratory Data Analysis & Segment Findings
5. Oracle SQL Implementation & Database Design
6. Microsoft Excel Segment Validation
7. Power BI Executive Dashboard
8. Streamlit Interactive Application
9. Strategic Recommendations & Business Impact
10. Limitations & Future Scope
11. Conclusion & References

---

## 1. Introduction & Problem Statement
In retail financial services, client acquisition is cost-intensive. Losing existing depositors directly compromises net interest margins and cross-selling revenue. This project analyzes customer demographic, financial, and behavioral factors to uncover attrition triggers and assist branch managers in designing proactive retention campaigns.

---

## 2. Methodology & Multi-Tool Architecture
The project employs a 5-tier analytics stack:
1. **Python (NumPy, Pandas):** Data synthesis, cleaning, imputation, and statistical modeling.
2. **Oracle SQL (19c/21c):** Relational schema, DDL constraints, SQL*Loader data pipelines, analytical queries, and views.
3. **Microsoft Excel:** Independent manual verification of customer segments via dynamic Pivot/COUNTIFS formulas.
4. **Microsoft Power BI:** 3-page interactive executive business intelligence report with DAX measures.
5. **Streamlit (Python, Plotly):** Live web-based customer intelligence portal with real-time multi-dimensional slicing.

---

## 3. Data Cleaning & Remediation Audit
From the 5,015 raw records generated, 15 duplicate accounts were purged, 35 gender casing discrepancies standardized, 30 geography casing errors corrected, 7 out-of-range sensor values flagged, and 82 missing entries (Age, Credit Score, Salary) imputed with median benchmarks. Post-cleaning data integrity stands at **100% across 5,000 unique records**.

---

## 4. Key Segment Findings
- **Overall Portfolio:** 5,000 Customers | 1,098 Churned | 3,902 Retained | Churn Rate: **21.96%**.
- **Complaints Impact:** Filing a formal complaint raises churn from 17.19% to **43.41%** (2.5x increase).
- **Geographic Vulnerability:** Germany accounts churn at **29.12%**, significantly exceeding France (19.88%) and Spain (19.32%).
- **Product Sweet Spot:** Customers utilizing **2 bank products** exhibit the lowest churn (**15.14%**). Accounts with 1 product churn at 26.25%, and 3+ products churn at over 42%.
- **Active Membership:** Active account usage cuts churn in half (**15.03%** vs. **29.00%** for inactive members).

---

## 5. Strategic Recommendations for Bank Management
1. **24-Hour Complaint Interception Protocol:** Institute a dedicated customer resolution desk to resolve formal grievances within 24 hours.
2. **Cross-Selling Second Products:** Target single-product depositors with pre-approved credit cards or high-yield savings accounts.
3. **German Regional Retention Campaign:** Audit account fee structures and competitor offerings in Germany to stem local defection.
4. **Senior Banking Care:** Introduce personalized wealth transition and retirement advisory services for clients aged 50+.

---

## 6. Limitations & Future Scope
- **Limitations:** Analysis uses synthetic cross-sectional data; longitudinal time-series transaction streams were not simulated.
- **Future Scope:** Integrating machine learning classification algorithms (Logistic Regression, Random Forest, XGBoost) to assign predictive churn risk scores to live customer accounts.
