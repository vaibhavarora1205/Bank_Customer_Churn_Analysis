"""
test_pipeline.py
----------------
End-to-end automated testing and validation script.
Verifies dataset generation, unique constraints, data cleaning,
KPI equations, and segment-wise calculations against expected logic.
Outputs a detailed test log to reports/test_results.csv.
"""

import os
import pandas as pd
import numpy as np


def run_pipeline_tests():
    print("=========================================================")
    print("Stage 9: Automated Testing & Pipeline Validation")
    print("=========================================================")

    test_records = []

    def log_test(test_id, test_name, expected, actual, passed, details=""):
        status = "PASSED" if passed else "FAILED"
        print(f"[{status}] {test_id}: {test_name} | Expected: {expected} | Actual: {actual}")
        test_records.append({
            "Test_ID": test_id,
            "Test_Name": test_name,
            "Expected": str(expected),
            "Actual": str(actual),
            "Status": status,
            "Details": details
        })

    # Test 1: File Existence Checks
    raw_exists = os.path.exists(os.path.join("data", "raw", "bank_customers_raw.csv"))
    clean_exists = os.path.exists(os.path.join("data", "clean", "bank_customers_clean.csv"))
    dict_exists = os.path.exists(os.path.join("data", "Data_Dictionary.xlsx"))
    kpis_exists = os.path.exists(os.path.join("reports", "kpis.json"))
    summary_exists = os.path.exists(os.path.join("reports", "analysis_summary.csv"))
    nb_exists = os.path.exists(os.path.join("notebooks", "Bank_Churn_Analysis.ipynb"))

    all_files_present = all([raw_exists, clean_exists, dict_exists, kpis_exists, summary_exists, nb_exists])
    log_test(
        "T01",
        "Project Deliverable Files Existence",
        "All required files exist",
        "All files present" if all_files_present else "Some files missing",
        all_files_present,
        "Checked raw CSV, clean CSV, Excel dictionary, JSON KPIs, summary CSV, and Jupyter notebook"
    )

    # Load cleaned dataset
    clean_path = os.path.join("data", "clean", "bank_customers_clean.csv")
    df = pd.read_csv(clean_path)

    # Test 2: Customer IDs Uniqueness
    total_rows = len(df)
    unique_ids = df["CustomerID"].nunique()
    log_test(
        "T02",
        "Unique Customer Identifier Integrity",
        f"{total_rows} unique IDs",
        f"{unique_ids} unique IDs",
        total_rows == unique_ids,
        "Every bank customer must have a strictly unique CustomerID"
    )

    # Test 3: Total Row Count Check
    log_test(
        "T03",
        "Cleaned Dataset Record Count",
        5000,
        total_rows,
        total_rows == 5000,
        "Cleaned dataset after deduplication should match expected 5000 records"
    )

    # Test 4: Absence of Nulls in Cleaned Data
    total_nulls = int(df.isnull().sum().sum())
    log_test(
        "T04",
        "Zero Missing Values Post-Cleaning",
        0,
        total_nulls,
        total_nulls == 0,
        "All missing ages, salaries, and credit scores must be properly imputed"
    )

    # Test 5: Required Columns Present
    required_cols = [
        "CustomerID", "Surname", "CreditScore", "Geography", "Gender",
        "Age", "Tenure", "Balance", "NumOfProducts", "HasCrCard",
        "IsActiveMember", "EstimatedSalary", "Complain", "SatisfactionScore", "Exited"
    ]
    missing_cols = [col for col in required_cols if col not in df.columns]
    log_test(
        "T05",
        "Required Schema Columns Presence",
        "0 missing columns",
        f"{len(missing_cols)} missing columns",
        len(missing_cols) == 0,
        f"Missing: {missing_cols}" if missing_cols else "All 15 core columns present + AgeGroup derived column"
    )

    # Test 6: Churned + Retained == Total Customers
    churned = int(df["Exited"].sum())
    retained = int((df["Exited"] == 0).sum())
    sum_check = churned + retained
    log_test(
        "T06",
        "Churned + Retained Conservation Law",
        total_rows,
        sum_check,
        sum_check == total_rows,
        f"Churned ({churned}) + Retained ({retained}) = {sum_check} vs Total ({total_rows})"
    )

    # Test 7: Overall Churn Rate Calculation Correctness
    calculated_churn_rate = round((churned / total_rows) * 100, 2)
    expected_churn_rate = 21.96
    log_test(
        "T07",
        "Overall Churn Rate Calculation Accuracy",
        expected_churn_rate,
        calculated_churn_rate,
        abs(calculated_churn_rate - expected_churn_rate) < 0.05,
        f"Calculation: ({churned} / {total_rows}) * 100 = {calculated_churn_rate}%"
    )

    # Test 8: Manual Verification of Segment 1 - Geography (Germany)
    germany_df = df[df["Geography"] == "Germany"]
    germany_total = len(germany_df)
    germany_churn = germany_df["Exited"].sum()
    germany_rate = round((germany_churn / germany_total) * 100, 2)
    log_test(
        "T08",
        "Manual Segment Validation: Geography = Germany",
        "Churned: 350 / 1202 (29.12%)",
        f"Churned: {germany_churn} / {germany_total} ({germany_rate}%)",
        germany_total == 1202 and germany_churn == 350 and germany_rate == 29.12,
        "Cross-verification of German branch customer attrition calculation"
    )

    # Test 9: Manual Verification of Segment 2 - Active Member Status (Inactive)
    inactive_df = df[df["IsActiveMember"] == 0]
    inactive_total = len(inactive_df)
    inactive_churn = inactive_df["Exited"].sum()
    inactive_rate = round((inactive_churn / inactive_total) * 100, 2)
    log_test(
        "T09",
        "Manual Segment Validation: Inactive Members",
        "Churned: 719 / 2479 (29.00%)",
        f"Churned: {inactive_churn} / {inactive_total} ({inactive_rate}%)",
        inactive_total == 2479 and inactive_churn == 719 and inactive_rate == 29.0,
        "Cross-verification of inactive member attrition calculation"
    )

    # Test 10: Manual Verification of Segment 3 - Complaints (Complaint Filed = 1)
    complain_df = df[df["Complain"] == 1]
    complain_total = len(complain_df)
    complain_churn = complain_df["Exited"].sum()
    complain_rate = round((complain_churn / complain_total) * 100, 2)
    log_test(
        "T10",
        "Manual Segment Validation: Customer Complaints",
        "Churned: 395 / 910 (43.41%)",
        f"Churned: {complain_churn} / {complain_total} ({complain_rate}%)",
        complain_total == 910 and complain_churn == 395 and complain_rate == 43.41,
        "Cross-verification of complaint-driven attrition calculation"
    )

    # Test 11: Valid Numerical Range Boundaries
    age_valid = (df["Age"].min() >= 18) and (df["Age"].max() <= 100)
    cs_valid = (df["CreditScore"].min() >= 350) and (df["CreditScore"].max() <= 850)
    log_test(
        "T11",
        "Numerical Domain Value Boundaries (Age & CreditScore)",
        "Age in [18, 100], CreditScore in [350, 850]",
        f"Age in [{df['Age'].min()}, {df['Age'].max()}], CreditScore in [{df['CreditScore'].min()}, {df['CreditScore'].max()}]",
        age_valid and cs_valid,
        "Verified all values respect real-world banking domain limits"
    )

    # Save test results
    results_df = pd.DataFrame(test_records)
    out_path = os.path.join("reports", "test_results.csv")
    results_df.to_csv(out_path, index=False)
    print(f"\n[SUCCESS] Test results successfully saved to: {out_path}")

    all_passed = all(r["Status"] == "PASSED" for r in test_records)
    print(f"\nOverall Test Pipeline Status: {'ALL TESTS PASSED (11/11)' if all_passed else 'SOME TESTS FAILED'}")

    return results_df


if __name__ == "__main__":
    run_pipeline_tests()
