# Power BI Dashboard Implementation Guide
**Project:** Bank Customer Churn Analysis  
**Data Source:** `data/clean/bank_customers_clean.csv`

This guide provides exact, step-by-step instructions to build the **Bank Customer Churn Analysis Dashboard** in Power BI Desktop. The dashboard consists of 3 structured pages:
1. **Executive Overview**
2. **Customer Segmentation**
3. **Churn Deep-Dive Analysis**

---

## 1. Connecting Data to Power BI Desktop

1. Open **Power BI Desktop**.
2. Click **Get Data** > **Text/CSV**.
3. Navigate to and select:
   `D:\bank_churn_anti\data\clean\bank_customers_clean.csv`
4. In the preview window, verify that delimiter is set to **Comma** and encoding to **65001: UTF-8**.
5. Click **Load**.

---

## 2. Key DAX Measures to Create

In the **Modeling** or **Home** tab, click **New Measure** and create the following standard DAX formulas. (Tip: Create a dedicated table called `_Measures` or store them in `bank_customers_clean`):

```dax
// 1. Total Customers
Total Customers = COUNTROWS('bank_customers_clean')

// 2. Churned Customers
Churned Customers = CALCULATE(
    COUNTROWS('bank_customers_clean'),
    'bank_customers_clean'[Exited] = 1
)

// 3. Retained Customers
Retained Customers = CALCULATE(
    COUNTROWS('bank_customers_clean'),
    'bank_customers_clean'[Exited] = 0
)

// 4. Overall Churn Rate (%)
Churn Rate = DIVIDE([Churned Customers], [Total Customers], 0)

// 5. Overall Retention Rate (%)
Retention Rate = DIVIDE([Retained Customers], [Total Customers], 0)

// 6. Average Balance
Average Balance = AVERAGE('bank_customers_clean'[Balance])

// 7. Average Customer Age
Average Age = AVERAGE('bank_customers_clean'[Age])
```

*Formatting Tip:*
- Format `Churn Rate` and `Retention Rate` as **Percentage** (`0.0%`).
- Format `Average Balance` as **Currency** (`€#,##0`).
- Format `Total Customers`, `Churned Customers`, and `Retained Customers` as **Whole Number** with comma separators.

---

## 3. Global Dashboard Theme & Styling
- **Canvas Background:** `#F8F9FA` (Soft neutral light grey)
- **Primary Accent / Retention Color:** `#2B5C8F` (Navy blue)
- **Warning / Churn Color:** `#D9534F` (Coral / Crimson red)
- **Neutral Accent:** `#5C6B73` (Slate grey)
- **Top Header Banner:** Dark navy `#1B2A4A` banner with white title text across all 3 pages.

---

## 4. Page 1: Executive Overview

**Objective:** Give bank executives an immediate bird's-eye view of portfolio retention health and geographic churn distribution.

### Layout & Visuals:
1. **Top Slicers:**
   - **Geography Slicer:** Drop `Geography` into a horizontal button/tile slicer (`France`, `Germany`, `Spain`).
   - **Gender Slicer:** Drop `Gender` (`Female`, `Male`).

2. **KPI Scorecards (Row of 5 Card Visuals):**
   - **Card 1:** `Total Customers` (Displays: `5,000`)
   - **Card 2:** `Retained Customers` (Displays: `3,902`)
   - **Card 3:** `Churned Customers` (Displays: `1,098`)
   - **Card 4:** `Churn Rate` (Displays: `22.0%` with red accent)
   - **Card 5:** `Retention Rate` (Displays: `78.0%` with navy blue accent)

3. **Chart 1 (Donut Chart) – Churn vs Retained Proportion:**
   - **Legend:** `Exited` (Format 0 as "Retained", 1 as "Churned")
   - **Values:** `[Total Customers]`
   - **Data Colors:** Retained = `#2B5C8F`, Churned = `#D9534F`

4. **Chart 2 (Clustered Column Chart) – Geography-wise Churn & Retention:**
   - **X-axis:** `Geography`
   - **Y-axis:** `[Churn Rate]` (or clustered columns for `[Retained Customers]` and `[Churned Customers]`)
   - **Data Labels:** Turn On to show exact percentages (`Germany: 29.1%`, `France: 19.9%`, `Spain: 19.3%`).

5. **Executive Summary Callout Box:**
   - Text Card: *"Overall bank churn stands at 21.96%. German accounts show an elevated churn rate of 29.12%, demanding localized regional retention campaigns."*

---

## 5. Page 2: Customer Segmentation

**Objective:** Dissect customer attrition across demographic life-stages, account engagement, and product holdings.

### Layout & Visuals:
1. **Top Slicers:**
   - `Geography` and `AgeGroup` dropdown slicers.

2. **Chart 1 (Clustered Bar Chart) – Churn Rate by Age Group:**
   - **Y-axis:** `AgeGroup` (`Below 30`, `30-40`, `41-50`, `51-60`, `Above 60`)
   - **X-axis:** `[Churn Rate]`
   - **Insight:** Highlights attrition escalation in senior age cohorts (>40 years).

3. **Chart 2 (100% Stacked Bar Chart) – Churn by Gender:**
   - **Y-axis:** `Gender`
   - **X-axis:** `[Churned Customers]`, `[Retained Customers]`
   - **Insight:** Female churn (25.1%) vs Male churn (19.2%).

4. **Chart 3 (Clustered Column Chart) – Churn Rate by Number of Products:**
   - **X-axis:** `NumOfProducts` (1, 2, 3, 4)
   - **Y-axis:** `[Churn Rate]`
   - **Insight:** 2 products has lowest attrition (15.1%); 1 product (26.3%) and 3+ products (>42%) are churn risks.

5. **Chart 4 (Donut / Card Visual) – Active vs Inactive Member Churn:**
   - **Legend:** `IsActiveMember` (0 = Inactive, 1 = Active)
   - **Values:** `[Churn Rate]`
   - **Observation:** Inactive members churn at 29.0% vs 15.0% for active members.

6. **Chart 5 (Histogram / Area Chart) – Account Balance Distribution:**
   - **X-axis:** `Balance` (Binned into €25k increments)
   - **Y-axis:** `[Total Customers]`
   - **Legend:** `Exited`

---

## 6. Page 3: Churn Deep-Dive Analysis

**Objective:** Analyze service satisfaction, complaint impact, and credit score correlations.

### Layout & Visuals:
1. **Top Slicers:**
   - `IsActiveMember` and `NumOfProducts`.

2. **Chart 1 (Clustered Column Chart) – Churn Rate by Complaint Status:**
   - **X-axis:** `Complain` (0 = No Complaint, 1 = Complaint Filed)
   - **Y-axis:** `[Churn Rate]`
   - **Data Label:** Highlights complaint churn at **43.4%** vs non-complaint at **17.2%**.

3. **Chart 2 (Line / Column Chart) – Churn Rate across Satisfaction Scores:**
   - **X-axis:** `SatisfactionScore` (1 to 5)
   - **Y-axis:** `[Churn Rate]`
   - **Data Points:** Scores 1 & 2 (~27-31%) vs Scores 4 & 5 (~14.6%).

4. **Chart 3 (Scatter Plot / Column Chart) – Credit Score Analysis:**
   - **X-axis:** `CreditScore` (or grouped into Poor <580, Fair 580-669, Good 670-739, Excellent 740+)
   - **Y-axis:** `[Churn Rate]`

5. **Key Takeaway Insights Card (Summary Table / Text):**
   - **Primary Churn Risk:** Customer Complaints (43.4% churn)
   - **Secondary Risk:** High-product overload / single-product disengagement
   - **Target Retention Segment:** Senior accounts (Age > 50) and German branches
   - **Protective Factors:** Active membership (cuts churn in half) and 2-product holdings.

---

## 7. Saving the Report
Once built in Power BI Desktop:
1. Save the file as:
   `D:\bank_churn_anti\powerbi\Bank_Churn_Analysis.pbix`
2. Publish to Power BI Service (optional) or present directly from Desktop.
