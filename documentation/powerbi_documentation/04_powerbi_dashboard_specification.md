# Power BI Dashboard Specification & Layout Documentation
**Project:** Bank Customer Churn Analysis  
**Data Source:** `data/clean/bank_customers_clean.csv`  
**Current Dashboard Status:** Completed manually by the student in Microsoft Power BI Desktop. The `.pbix` file will be deposited into `powerbi/` prior to final submission.

---

## 1. Executive Color Theme & Visual Standards
- **Primary / Retained Color:** Deep Navy Blue (`#1B365D`)
- **Warning / Churn Color:** Coral Crimson (`#D9534F`)
- **Canvas Background:** Neutral Slate (`#F8FAFC`) with soft white visual cards (`#FFFFFF`)
- **Typography:** Segoe UI / Segoe UI Bold

---

## 2. Page-by-Page Visual Architecture

### Page 1: Executive Overview
- **Header:** `Bank Customer Churn Analysis — Executive Overview`
- **Global Slicers:** `Geography` (Tile buttons: France, Germany, Spain) and `Gender` (Male, Female).
- **Executive KPI Cards (5 Cards in Row):**
  1. `Total Customers`: Displays **5,000**
  2. `Retained Customers`: Displays **3,902**
  3. `Churned Customers`: Displays **1,098**
  4. `Churn Rate`: Displays **22.0%** (with red alert styling)
  5. `Retention Rate`: Displays **78.0%** (with green/navy styling)
- **Donut Chart (Attrition Split):** Shows 78.0% Retained vs 22.0% Churned.
- **Clustered Column Chart (Geographic Risk):**
  - Germany: **29.1%** churn rate
  - France: **19.9%** churn rate
  - Spain: **19.3%** churn rate
- **Summary Callout Card:** Strategic takeaway highlighting German regional flight risk.

### Page 2: Customer Demographic and Product Segmentation
- **Header:** `Customer Demographic & Product Segmentation`
- **Slicers:** `Geography` dropdown and `AgeGroup` dropdown.
- **Bar Chart (Age Group Attrition):**
  - Displays steady churn escalation: Below 30 (18.2%), 30–40 (16.0%), 41–50 (29.5%), 51–60 (33.9%), Above 60 (36.5%).
- **Stacked Bar Chart (Gender Comparison):** Female churn (25.1%) vs Male churn (19.2%).
- **Column Chart (Product Holdings):** Demonstrates that 2 products yield optimal retention (15.1% churn) compared to 1 product (26.3%) and 3+ products (>42%).
- **Donut Visual (Member Activity):** Highlights inactive account holder risk (29.0% vs 15.0% for active members).
- **Balance Distribution Chart:** Histogram of account balances grouped by churn outcome.

### Page 3: Churn Deep-Dive Analysis
- **Header:** `Root Cause & Service Experience Analysis`
- **Slicers:** `IsActiveMember` and `NumOfProducts`.
- **Column Chart (Complaint Impact):** Compares 43.4% churn for complaining clients vs 17.2% for non-complaining clients.
- **Line Chart (Satisfaction Scores 1 to 5):** Shows attrition dropping steeply as satisfaction increases from Score 1 (30.9%) to Score 5 (14.6%).
- **Credit Score Distribution Chart:** Balance and creditworthiness dispersion across attrition groups.
- **Recommendations Callout Box:** Four pillars for bank executive intervention.
