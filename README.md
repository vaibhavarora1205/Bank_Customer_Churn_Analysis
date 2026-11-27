# Bank Customer Churn Analysis

A practical, end-to-end Data Analytics project built for second-year B.Tech CSE (HCL Data Analytics Training).

---

## 📌 Project Overview
- **Domain:** Banking & Financial Services
- **Goal:** Analyze bank customer churn, uncover high-attrition segments, identify key retention drivers, and present actionable insights through an interactive 3-page Power BI dashboard.
- **Approach:** Pure descriptive & exploratory data analytics (no machine learning, no SQL, clean beginner-friendly Python).

---

## 🛠️ Technology Stack
- **Python 3.x**
- **Pandas & NumPy** (Data manipulation and simulation)
- **Matplotlib & Seaborn** (Statistical visualizations)
- **Jupyter Notebook** (Interactive EDA)
- **Microsoft Excel** (Data dictionary & quality checks)
- **Microsoft Power BI** (Interactive 3-page executive reporting)

---

## 📁 Repository Structure

```text
Bank-Customer-Churn-Analysis/
│
├── data/
│   ├── raw/
│   │   └── bank_customers_raw.csv         # 5,015 records with controlled data issues
│   ├── clean/
│   │   └── bank_customers_clean.csv       # 5,000 clean records ready for Power BI
│   └── Data_Dictionary.xlsx               # Excel data dictionary
│
├── src/
│   ├── 01_generate_data.py                # Synthetic banking data generator (seed 42)
│   ├── 02_clean_data.py                   # Data cleaning, deduplication, imputation
│   └── 03_analysis.py                     # Segment-wise churn calculations & KPI export
│
├── notebooks/
│   └── Bank_Churn_Analysis.ipynb          # End-to-end 14-step EDA notebook
│
├── reports/
│   ├── charts/                            # 10 exported analytical visualization PNGs
│   ├── kpis.json                          # Core portfolio KPIs in JSON format
│   ├── analysis_summary.csv               # Segment churn breakdown table
│   ├── data_quality_log.csv               # Log of data anomalies and cleaning actions
│   └── test_results.csv                   # 11 automated test validation results
│
├── powerbi/
│   └── Power_BI_Dashboard_Guide.md        # Exact step-by-step 3-page dashboard guide & DAX
│
└── tests/
    └── test_pipeline.py                   # Automated pipeline tests & cross-validations
```

---

## 🚀 How to Run the Project

1. **Generate Data:**
   ```bash
   python src/01_generate_data.py
   ```
2. **Clean Data:**
   ```bash
   python src/02_clean_data.py
   ```
3. **Run Segment Analysis & Export KPIs:**
   ```bash
   python src/03_analysis.py
   ```
4. **Run Test Suite:**
   ```bash
   python tests/test_pipeline.py
   ```
5. **Open Jupyter Notebook:**
   ```bash
   jupyter notebook notebooks/Bank_Churn_Analysis.ipynb
   ```

---

## 📊 Key Findings & Business Insights
1. **Overall Portfolio:** Total Customers = 5,000; Churned = 1,098; Retained = 3,902; **Overall Churn Rate = 21.96%**.
2. **Complaints Impact:** Customers lodging a formal complaint have an alarming **43.41%** churn rate vs **17.19%** for non-complaining customers.
3. **Geographic Risk:** German customers exhibit the highest regional churn at **29.12%** (France: 19.88%, Spain: 19.32%).
4. **Age Factor:** Churn escalates sharply above age 40, reaching **36.45%** for customers over 60.
5. **Product Loyalty Sweet Spot:** Customers with **2 products** have the lowest churn (**15.14%**), whereas single-product (26.25%) or 3+ products (>42%) indicate flight risk.
6. **Activity Effect:** Active members churn at half the rate (**15.03%**) of inactive accounts (**29.00%**).
