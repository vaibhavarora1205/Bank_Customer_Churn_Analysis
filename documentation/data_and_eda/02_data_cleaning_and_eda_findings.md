# Data Cleaning, Quality Assurance & Exploratory Analysis Report
**Dataset:** Bank Customer Churn Records (Cleaned: 5,000 rows, 16 columns)  

---

## 1. Data Cleaning & Remediation Audit

| Anomaly Identified | Rows Affected | Root Cause / Issue | Remediation Method Applied |
| :--- | :---: | :--- | :--- |
| **Duplicate Customer Records** | 15 | Repeated network transmission / export redundancy | Removed via `drop_duplicates(subset=['CustomerID'])`, keeping first occurrence |
| **Inconsistent Gender Values** | 35 | Inconsistent casing & abbreviations (`'F'`, `'male'`, `'FEMALE'`) | Standardized strictly to `'Male'` and `'Female'` |
| **Inconsistent Geography Values** | 30 | Casing discrepancies (`'germany'`, `'FRANCE'`) | Standardized to title-casing (`'France'`, `'Germany'`, `'Spain'`) |
| **Out-of-Range Ages** | 4 | Corrupted data (`-3`, `0`, `145`, `160` years) | Flagged as null and imputed with median age (**36**) |
| **Out-of-Bounds Credit Scores** | 3 | Sensor/encoding errors (`120`, `999`, `1050`) | Flagged as null and imputed with median score (**647**) |
| **Missing Values in Age** | 24 | Incomplete onboarding profile | Imputed using overall median age (**36 years**) |
| **Missing Values in CreditScore** | 28 | Bureau scoring unavailable at import | Imputed using overall median credit score (**647**) |
| **Missing Values in EstimatedSalary**| 30 | Unreported optional field | Imputed using overall median salary (**€105,014.90**) |

---

## 2. Core Business KPI Calculations & Definitions

- **Total Customers ($N$):** $5,000$
- **Retained Customers ($R$):** $\sum (Exited = 0) = 3,902$ ($78.04\%$)
- **Churned Customers ($C$):** $\sum (Exited = 1) = 1,098$ ($21.96\%$)
- **Overall Churn Rate:** $\frac{C}{N} \times 100 = \frac{1098}{5000} \times 100 = 21.96\%$
- **Overall Retention Rate:** $\frac{R}{N} \times 100 = \frac{3902}{5000} \times 100 = 78.04\%$
- **Average Customer Age:** $38.4\text{ years}$
- **Average Account Balance:** $€79,309.40$
- **Average Estimated Salary:** $€106,590.98$
- **Average Credit Score:** $647.6$

---

## 3. Top Three Primary Churn Drivers (Empirical Findings)

### 🥇 Driver 1: Customer Service Complaints
- **Finding:** Customers who filed a formal complaint experienced a **43.41% churn rate** (395 churned out of 910), compared to only **17.19%** for non-complaining customers.
- **Impact Factor:** 2.52x increase in churn probability.
- **Actionable Recommendation:** Deploy an automated SLA alert in branch CRM systems that flags unresolved customer complaints within 24 hours.

### 🥈 Driver 2: Extreme Product Counts (Lack of 2-Product Loyalty)
- **Finding:** Customers with **2 products** have the lowest churn rate (**15.14%**). Customers with 1 product churn at **26.25%**, while customers holding 3 or 4 products churn at **42.2% – 47.7%**.
- **Impact Factor:** Single-product customers lack product stickiness, whereas 3+ product holders experience fee fatigue and process complexity.
- **Actionable Recommendation:** Cross-sell a secondary savings or credit product to single-product accounts; simplify fee transparency for multi-product holders.

### 🥉 Driver 3: Demographic Aging (Age > 50 Years)
- **Finding:** Churn rises sharply across age brackets:
  - 30–40 years: **15.98%**
  - 41–50 years: **29.50%**
  - 51–60 years: **33.91%**
  - Above 60 years: **36.45%**
- **Impact Factor:** Customers aged 50+ churn at more than double the rate of young adults.
- **Actionable Recommendation:** Introduce dedicated senior wealth transition advisory programs and retirement planning perks.
