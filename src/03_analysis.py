"""
03_analysis.py
--------------
Calculates high-level KPIs and segmented churn metrics across demographics,
products, activity, and complaints. Saves outputs as JSON and CSV for Power BI verification.
"""

import os
import json
import pandas as pd
import numpy as np


def run_churn_analysis():
    print("=========================================================")
    print("Stage 3: Customer Churn KPI & Segment Analysis")
    print("=========================================================")

    clean_path = os.path.join("data", "clean", "bank_customers_clean.csv")
    if not os.path.exists(clean_path):
        raise FileNotFoundError(f"Cleaned dataset not found at {clean_path}. Run 02_clean_data.py first.")

    df = pd.read_csv(clean_path)

    # 1. High-Level Core KPIs
    total_customers = int(len(df))
    churned_customers = int(df["Exited"].sum())
    retained_customers = int(total_customers - churned_customers)
    churn_rate = round(float((churned_customers / total_customers) * 100), 2)
    retention_rate = round(float((retained_customers / total_customers) * 100), 2)
    avg_age = round(float(df["Age"].mean()), 1)
    avg_balance = round(float(df["Balance"].mean()), 2)
    avg_salary = round(float(df["EstimatedSalary"].mean()), 2)
    avg_credit_score = round(float(df["CreditScore"].mean()), 1)

    kpi_dict = {
        "Total Customers": total_customers,
        "Churned Customers": churned_customers,
        "Retained Customers": retained_customers,
        "Overall Churn Rate (%)": churn_rate,
        "Retention Rate (%)": retention_rate,
        "Average Customer Age": avg_age,
        "Average Account Balance (€)": avg_balance,
        "Average Estimated Salary (€)": avg_salary,
        "Average Credit Score": avg_credit_score
    }

    print("\n--- Core Executive KPIs ---")
    for k, v in kpi_dict.items():
        print(f"  {k}: {v}")

    # 2. Segment-wise Churn Analysis
    segments_list = []

    def calculate_segment_churn(dimension_name: str, group_col: str):
        grouped = df.groupby(group_col, observed=False).agg(
            Total_Customers=("CustomerID", "count"),
            Churned_Customers=("Exited", "sum"),
            Retained_Customers=("Exited", lambda x: (x == 0).sum())
        ).reset_index()

        grouped["Dimension"] = dimension_name
        grouped.rename(columns={group_col: "Segment_Value"}, inplace=True)
        grouped["Segment_Value"] = grouped["Segment_Value"].astype(str)
        grouped["Churn_Rate_%"] = ((grouped["Churned_Customers"] / grouped["Total_Customers"]) * 100).round(2)
        grouped["Retention_Rate_%"] = ((grouped["Retained_Customers"] / grouped["Total_Customers"]) * 100).round(2)

        # Reorder columns
        cols = ["Dimension", "Segment_Value", "Total_Customers", "Churned_Customers", "Retained_Customers", "Churn_Rate_%", "Retention_Rate_%"]
        return grouped[cols]

    # Calculate for each required dimension
    segments_list.append(calculate_segment_churn("Geography", "Geography"))
    segments_list.append(calculate_segment_churn("Gender", "Gender"))
    segments_list.append(calculate_segment_churn("Age Group", "AgeGroup"))
    segments_list.append(calculate_segment_churn("Number of Products", "NumOfProducts"))
    segments_list.append(calculate_segment_churn("Active Member Status", "IsActiveMember"))
    segments_list.append(calculate_segment_churn("Complaint Lodged", "Complain"))
    segments_list.append(calculate_segment_churn("Satisfaction Score", "SatisfactionScore"))

    summary_df = pd.concat(segments_list, ignore_index=True)

    # Map readable labels for binary columns
    summary_df.loc[(summary_df["Dimension"] == "Active Member Status") & (summary_df["Segment_Value"] == "1"), "Segment_Value"] = "Active Member"
    summary_df.loc[(summary_df["Dimension"] == "Active Member Status") & (summary_df["Segment_Value"] == "0"), "Segment_Value"] = "Inactive Member"
    summary_df.loc[(summary_df["Dimension"] == "Complaint Lodged") & (summary_df["Segment_Value"] == "1"), "Segment_Value"] = "Complaint Lodged (Yes)"
    summary_df.loc[(summary_df["Dimension"] == "Complaint Lodged") & (summary_df["Segment_Value"] == "0"), "Segment_Value"] = "No Complaint (No)"

    # 3. Save KPIs and Summary Table
    os.makedirs("reports", exist_ok=True)
    kpi_file = os.path.join("reports", "kpis.json")
    with open(kpi_file, "w") as f:
        json.dump(kpi_dict, f, indent=4)
    print(f"\n[SAVED] KPIs JSON saved to: {kpi_file}")

    summary_file = os.path.join("reports", "analysis_summary.csv")
    summary_df.to_csv(summary_file, index=False)
    print(f"[SAVED] Segment analysis summary saved to: {summary_file}")

    print("\nSegment Analysis Summary Table:")
    print(summary_df.to_string(index=False))

    return kpi_dict, summary_df


if __name__ == "__main__":
    run_churn_analysis()
