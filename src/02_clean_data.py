"""
02_clean_data.py
----------------
Data Cleaning & Quality Assurance Script.
Performs inspection, handles duplicates, cleans inconsistent categoricals,
treats out-of-range anomalies and missing values, and logs all quality actions.
"""

import os
import pandas as pd
import numpy as np


def clean_bank_data():
    print("=========================================================")
    print("Stage 2: Cleaning Bank Customer Churn Dataset")
    print("=========================================================")

    # 1. Load the raw dataset
    raw_path = os.path.join("data", "raw", "bank_customers_raw.csv")
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at {raw_path}. Run 01_generate_data.py first.")

    df_raw = pd.read_csv(raw_path)
    df = df_raw.copy()
    print(f"Raw dataset loaded. Initial shape: {df.shape[0]} rows, {df.shape[1]} columns.")

    # Quality audit tracking list
    quality_log = []

    # -------------------------------------------------------------
    # 2. Check and Remove Duplicate Records
    # -------------------------------------------------------------
    # In banking data, duplicate customer records represent redundant logging or export errors.
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        df = df.drop_duplicates()
        quality_log.append({
            "Issue found": "Exact duplicate customer records",
            "Number of affected rows": int(dup_count),
            "Cleaning action performed": "Removed duplicate rows using drop_duplicates() keeping first occurrence"
        })
        print(f"[FIX] Removed {dup_count} duplicate records. Current rows: {len(df)}")

    # Check for CustomerID uniqueness
    id_dup_count = df["CustomerID"].duplicated().sum()
    if id_dup_count > 0:
        df = df.drop_duplicates(subset=["CustomerID"], keep="first")
        quality_log.append({
            "Issue found": "Duplicate CustomerIDs",
            "Number of affected rows": int(id_dup_count),
            "Cleaning action performed": "Retained primary customer record by unique CustomerID"
        })

    # -------------------------------------------------------------
    # 3. Standardize Categorical Values (Gender and Geography)
    # -------------------------------------------------------------
    # (a) Gender standardization
    # Raw data contains inconsistent values like 'female', 'F', 'MALE', 'm'
    def standardize_gender(val):
        if pd.isna(val):
            return "Female" # Reasonable mode fallback
        val_str = str(val).strip().upper()
        if val_str in ["FEMALE", "F"]:
            return "Female"
        elif val_str in ["MALE", "M"]:
            return "Male"
        return "Male"

    inconsistent_gender_mask = ~df["Gender"].isin(["Male", "Female"])
    gender_affected = inconsistent_gender_mask.sum()
    if gender_affected > 0:
        df["Gender"] = df["Gender"].apply(standardize_gender)
        quality_log.append({
            "Issue found": "Inconsistent casing and abbreviations in Gender column (e.g. 'F', 'male', 'FEMALE')",
            "Number of affected rows": int(gender_affected),
            "Cleaning action performed": "Standardized categorical values strictly to 'Male' and 'Female'"
        })
        print(f"[FIX] Standardized {gender_affected} inconsistent Gender values.")

    # (b) Geography standardization
    # Raw data contains casing anomalies like 'germany', 'FRANCE', etc.
    def standardize_geography(val):
        if pd.isna(val):
            return "France"
        val_str = str(val).strip().title()
        if val_str in ["France", "Germany", "Spain"]:
            return val_str
        return "France"

    inconsistent_geo_mask = ~df["Geography"].isin(["France", "Germany", "Spain"])
    geo_affected = inconsistent_geo_mask.sum()
    if geo_affected > 0:
        df["Geography"] = df["Geography"].apply(standardize_geography)
        quality_log.append({
            "Issue found": "Inconsistent text casing in Geography column (e.g. 'germany', 'FRANCE')",
            "Number of affected rows": int(geo_affected),
            "Cleaning action performed": "Standardized to proper title-casing ('France', 'Germany', 'Spain')"
        })
        print(f"[FIX] Standardized {geo_affected} inconsistent Geography values.")

    # -------------------------------------------------------------
    # 4. Handle Invalid Numerical Ranges (Outliers / Corrupt values)
    # -------------------------------------------------------------
    # (a) Age validation: Banking customers must be legal adults (>= 18) and realistic (< 100)
    invalid_age_mask = (df["Age"] < 18) | (df["Age"] > 100)
    age_invalid_count = invalid_age_mask.sum()
    if age_invalid_count > 0:
        # Replace out-of-range values with NaN for systematic median imputation
        df.loc[invalid_age_mask, "Age"] = np.nan
        quality_log.append({
            "Issue found": "Invalid Age values (<18 or >100 years, e.g. -3, 0, 145)",
            "Number of affected rows": int(age_invalid_count),
            "Cleaning action performed": "Flagged invalid ages as null and imputed with overall median age"
        })
        print(f"[FIX] Flagged {age_invalid_count} out-of-range Age entries.")

    # (b) CreditScore validation: FICO / Credit score standards are bounded between 350 and 850
    invalid_cs_mask = (df["CreditScore"] < 350) | (df["CreditScore"] > 850)
    cs_invalid_count = invalid_cs_mask.sum()
    if cs_invalid_count > 0:
        # Cap/bound values to standard boundary or replace with median
        df.loc[invalid_cs_mask, "CreditScore"] = np.nan
        quality_log.append({
            "Issue found": "Invalid CreditScore out of realistic range 350-850 (e.g. 120, 999, 1050)",
            "Number of affected rows": int(cs_invalid_count),
            "Cleaning action performed": "Flagged out-of-bounds credit scores as null and imputed with median credit score"
        })
        print(f"[FIX] Flagged {cs_invalid_count} out-of-bounds CreditScore entries.")

    # -------------------------------------------------------------
    # 5. Handle Missing Values
    # -------------------------------------------------------------
    # Impute missing Age using median age
    missing_age = df["Age"].isnull().sum()
    if missing_age > 0:
        median_age = round(df["Age"].median())
        df["Age"] = df["Age"].fillna(median_age)
        quality_log.append({
            "Issue found": "Missing values in Age column",
            "Number of affected rows": int(missing_age),
            "Cleaning action performed": f"Imputed missing Age with median value ({median_age} years)"
        })
        print(f"[FIX] Imputed {missing_age} missing Age records with median ({median_age}).")

    # Impute missing CreditScore using median credit score
    missing_cs = df["CreditScore"].isnull().sum()
    if missing_cs > 0:
        median_cs = round(df["CreditScore"].median())
        df["CreditScore"] = df["CreditScore"].fillna(median_cs)
        quality_log.append({
            "Issue found": "Missing values in CreditScore column",
            "Number of affected rows": int(missing_cs),
            "Cleaning action performed": f"Imputed missing CreditScore with median value ({median_cs})"
        })
        print(f"[FIX] Imputed {missing_cs} missing CreditScore records with median ({median_cs}).")

    # Impute missing EstimatedSalary using median salary
    missing_sal = df["EstimatedSalary"].isnull().sum()
    if missing_sal > 0:
        median_sal = round(df["EstimatedSalary"].median(), 2)
        df["EstimatedSalary"] = df["EstimatedSalary"].fillna(median_sal)
        quality_log.append({
            "Issue found": "Missing values in EstimatedSalary column",
            "Number of affected rows": int(missing_sal),
            "Cleaning action performed": f"Imputed missing EstimatedSalary with median value (€{median_sal:,.2f})"
        })
        print(f"[FIX] Imputed {missing_sal} missing EstimatedSalary records with median.")

    # -------------------------------------------------------------
    # 6. Correct Data Types & Formatting
    # -------------------------------------------------------------
    df["CustomerID"] = df["CustomerID"].astype(int)
    df["Surname"] = df["Surname"].astype(str)
    df["CreditScore"] = df["CreditScore"].astype(int)
    df["Geography"] = df["Geography"].astype(str)
    df["Gender"] = df["Gender"].astype(str)
    df["Age"] = df["Age"].astype(int)
    df["Tenure"] = df["Tenure"].astype(int)
    df["Balance"] = df["Balance"].round(2).astype(float)
    df["NumOfProducts"] = df["NumOfProducts"].astype(int)
    df["HasCrCard"] = df["HasCrCard"].astype(int)
    df["IsActiveMember"] = df["IsActiveMember"].astype(int)
    df["EstimatedSalary"] = df["EstimatedSalary"].round(2).astype(float)
    df["Complain"] = df["Complain"].astype(int)
    df["SatisfactionScore"] = df["SatisfactionScore"].astype(int)
    df["Exited"] = df["Exited"].astype(int)

    # -------------------------------------------------------------
    # 7. Add Derived Category Column for Easy Power BI / EDA Slicing
    # -------------------------------------------------------------
    # Age Group: Below 30, 30-40, 41-50, 51-60, Above 60
    age_bins = [0, 29, 40, 50, 60, 120]
    age_labels = ["Below 30", "30-40", "41-50", "51-60", "Above 60"]
    df["AgeGroup"] = pd.cut(df["Age"], bins=age_bins, labels=age_labels, right=True)

    # -------------------------------------------------------------
    # 8. Post-Cleaning Validation
    # -------------------------------------------------------------
    print("\n--- Post-Cleaning Validation ---")
    print(f"Final Cleaned Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Remaining Missing Values:\n{df.isnull().sum()[df.isnull().sum() > 0] if df.isnull().sum().sum() > 0 else 'None (0 missing)'}")
    print(f"Duplicate Customer IDs: {df['CustomerID'].duplicated().sum()}")
    print(f"Age Range: {df['Age'].min()} to {df['Age'].max()}")
    print(f"Credit Score Range: {df['CreditScore'].min()} to {df['CreditScore'].max()}")

    # -------------------------------------------------------------
    # 9. Save Cleaned Dataset and Quality Log
    # -------------------------------------------------------------
    clean_dir = os.path.join("data", "clean")
    reports_dir = "reports"
    os.makedirs(clean_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)

    clean_file_path = os.path.join(clean_dir, "bank_customers_clean.csv")
    df.to_csv(clean_file_path, index=False)
    print(f"[SAVED] Cleaned dataset saved to: {clean_file_path}")

    log_df = pd.DataFrame(quality_log)
    log_file_path = os.path.join(reports_dir, "data_quality_log.csv")
    log_df.to_csv(log_file_path, index=False)
    print(f"[SAVED] Data quality log saved to: {log_file_path}")

    print("\nData Quality Audit Summary Table:")
    print(log_df.to_string(index=False))

    return df, log_df


if __name__ == "__main__":
    clean_bank_data()
