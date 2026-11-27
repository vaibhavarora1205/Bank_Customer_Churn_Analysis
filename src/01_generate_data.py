"""
01_generate_data.py
-------------------
Synthetic Bank Customer Churn Data Generator.
Generates realistic bank customer records with controlled churn probabilities
and intentional minor data-quality anomalies for the data cleaning stage.
"""

import os
import numpy as np
import pandas as pd


def generate_bank_churn_data(n_records: int = 5000, random_state: int = 42) -> pd.DataFrame:
    """
    Generate synthetic bank customer records with realistic distributions,
    correlated churn behavior, and controlled data-quality issues.
    """
    np.random.seed(random_state)

    # 1. Primary identifiers
    # 5000 distinct customer IDs starting at 15600001
    customer_ids = np.arange(15600001, 15600001 + n_records)

    # Realistic surnames list
    surnames_pool = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
        "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
        "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
        "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark",
        "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King",
        "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores", "Green",
        "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
        "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz"
    ]
    surnames = np.random.choice(surnames_pool, size=n_records)

    # 2. Demographic & Account Features
    # CreditScore: roughly normal around 650, bounded between 350 and 850
    credit_scores = np.random.normal(loc=650, scale=95, size=n_records)
    credit_scores = np.clip(np.round(credit_scores), 350, 850).astype(int)

    # Geography: Three major European bank markets (France, Germany, Spain)
    geographies = np.random.choice(["France", "Germany", "Spain"], size=n_records, p=[0.50, 0.25, 0.25])

    # Gender: Male and Female
    genders = np.random.choice(["Male", "Female"], size=n_records, p=[0.54, 0.46])

    # Age: Right-skewed distribution, typical banking adult ages 18 to 85 (median around 37)
    # Using gamma distribution to simulate realistic customer age curve
    ages = 18 + np.random.gamma(shape=3.5, scale=5.8, size=n_records)
    ages = np.clip(np.round(ages), 18, 85).astype(int)

    # Tenure: 0 to 10 years with uniform distribution
    tenures = np.random.randint(0, 11, size=n_records)

    # Balance: In banking, many customers have 0 EUR (transactional only),
    # while others hold substantial deposits (mean ~110,000 EUR)
    has_zero_balance = np.random.binomial(n=1, p=0.32, size=n_records)
    positive_balances = np.random.normal(loc=115000, scale=38000, size=n_records)
    positive_balances = np.clip(positive_balances, 1000, 250000)
    balances = np.where(has_zero_balance == 1, 0.0, positive_balances)
    balances = np.round(balances, 2)

    # NumOfProducts: 1, 2, 3, or 4 products (most customers have 1 or 2)
    num_products = np.random.choice([1, 2, 3, 4], size=n_records, p=[0.50, 0.46, 0.03, 0.01])

    # HasCrCard: 1 if customer has a credit card, else 0 (approx 70% adoption)
    has_cr_card = np.random.choice([1, 0], size=n_records, p=[0.70, 0.30])

    # IsActiveMember: 1 if active, else 0 (approx 51% active)
    is_active = np.random.choice([1, 0], size=n_records, p=[0.51, 0.49])

    # EstimatedSalary: Uniform across realistic working salaries (10,000 to 200,000 EUR)
    salaries = np.round(np.random.uniform(11500, 199500, size=n_records), 2)

    # Complain: 1 if customer lodged a formal complaint, else 0 (~18% of customers)
    complains = np.random.choice([1, 0], size=n_records, p=[0.18, 0.82])

    # SatisfactionScore: Customer satisfaction rating 1 to 5
    satisfaction = np.random.choice([1, 2, 3, 4, 5], size=n_records, p=[0.15, 0.20, 0.30, 0.22, 0.13])

    # 3. Realistic Churn Probability Model (Log-odds based on banking domain factors)
    # Base churn log-odds corresponds to ~10% baseline
    log_odds = -2.2

    # Higher churn factors in banking:
    # - Older age groups (45-65) tend to churn more due to asset consolidation / pension changes
    age_effect = np.where(ages > 50, 1.1, np.where(ages > 40, 0.6, -0.2))

    # - Customers in Germany historically exhibit higher churn in this European banking dataset
    geo_effect = np.where(geographies == "Germany", 0.75, 0.0)

    # - Inactive members are significantly more likely to leave
    active_effect = np.where(is_active == 0, 0.70, -0.40)

    # - Formal complaints are a primary driver of bank churn
    complain_effect = np.where(complains == 1, 1.5, -0.2)

    # - Low satisfaction ratings increase churn likelihood
    sat_effect = np.where(satisfaction <= 2, 0.5, np.where(satisfaction >= 4, -0.4, 0.0))

    # - Customers with 3 or 4 products or only 1 product have higher churn than those with 2 products
    prod_effect = np.where(num_products >= 3, 1.2, np.where(num_products == 1, 0.3, -0.6))

    # - Female customers exhibit slightly higher attrition in some segments
    gender_effect = np.where(genders == "Female", 0.25, -0.15)

    # - Very low credit scores (< 500) have slight financial distress attrition
    credit_effect = np.where(credit_scores < 500, 0.4, 0.0)

    # Total log-odds with some random noise so churn is not deterministic
    noise = np.random.normal(loc=0.0, scale=0.35, size=n_records)
    total_log_odds = (
        log_odds
        + age_effect
        + geo_effect
        + active_effect
        + complain_effect
        + sat_effect
        + prod_effect
        + gender_effect
        + credit_effect
        + noise
    )

    # Sigmoid function to obtain probabilities bounded between [0, 1]
    churn_probs = 1.0 / (1.0 + np.exp(-total_log_odds))

    # Draw binary outcome Exited (1 = Churned, 0 = Retained)
    exited = np.random.binomial(n=1, p=churn_probs)

    # Assemble raw DataFrame
    df = pd.DataFrame({
        "CustomerID": customer_ids,
        "Surname": surnames,
        "CreditScore": credit_scores,
        "Geography": geographies,
        "Gender": genders,
        "Age": ages,
        "Tenure": tenures,
        "Balance": balances,
        "NumOfProducts": num_products,
        "HasCrCard": has_cr_card,
        "IsActiveMember": is_active,
        "EstimatedSalary": salaries,
        "Complain": complains,
        "SatisfactionScore": satisfaction,
        "Exited": exited
    })

    # 4. Introduce Controlled Data-Quality Issues for the Cleaning Stage
    # (a) Missing values in CreditScore (~25 rows), Age (~20 rows), EstimatedSalary (~30 rows)
    missing_cs_idx = np.random.choice(df.index, size=25, replace=False)
    df.loc[missing_cs_idx, "CreditScore"] = np.nan

    missing_age_idx = np.random.choice(df.index, size=20, replace=False)
    df.loc[missing_age_idx, "Age"] = np.nan

    missing_sal_idx = np.random.choice(df.index, size=30, replace=False)
    df.loc[missing_sal_idx, "EstimatedSalary"] = np.nan

    # (b) Inconsistent categorical text casing/formatting
    # Some 'female', 'F', 'male', 'M' variations
    cat_gender_idx = np.random.choice(df.index, size=35, replace=False)
    for idx in cat_gender_idx:
        cur = df.loc[idx, "Gender"]
        if cur == "Female":
            df.loc[idx, "Gender"] = np.random.choice(["female", "FEMALE", "F"])
        else:
            df.loc[idx, "Gender"] = np.random.choice(["male", "MALE", "M"])

    # Geography text inconsistencies (e.g., 'germany', 'spain', 'france', 'GERMANY')
    cat_geo_idx = np.random.choice(df.index, size=30, replace=False)
    for idx in cat_geo_idx:
        cur = df.loc[idx, "Geography"]
        df.loc[idx, "Geography"] = cur.lower() if np.random.rand() > 0.5 else cur.upper()

    # (c) A few invalid/out-of-range values
    # Age <= 0 or extreme (e.g., -5, 150) in 4 records
    invalid_age_idx = np.random.choice(df.index, size=4, replace=False)
    df.loc[invalid_age_idx[0], "Age"] = -3
    df.loc[invalid_age_idx[1], "Age"] = 0
    df.loc[invalid_age_idx[2], "Age"] = 145
    df.loc[invalid_age_idx[3], "Age"] = 160

    # Credit score out-of-bounds (e.g. 950, 150) in 3 records
    invalid_cs_idx = np.random.choice(df.index, size=3, replace=False)
    df.loc[invalid_cs_idx[0], "CreditScore"] = 999
    df.loc[invalid_cs_idx[1], "CreditScore"] = 120
    df.loc[invalid_cs_idx[2], "CreditScore"] = 1050

    # (d) Duplicate records (e.g., 15 exact duplicate rows appended)
    dup_indices = np.random.choice(df.index, size=15, replace=False)
    duplicates = df.loc[dup_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)

    return df


def main():
    print("=========================================================")
    print("Stage 1: Generating Synthetic Bank Customer Dataset")
    print("=========================================================")

    # Ensure output directory exists
    output_dir = os.path.join("data", "raw")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "bank_customers_raw.csv")

    df = generate_bank_churn_data(n_records=5000, random_state=42)
    df.to_csv(output_path, index=False)

    print(f"\n[SUCCESS] Raw dataset successfully saved to: {output_path}")
    print(f"Total Rows Generated (including 15 intentional duplicates): {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print("\nColumns List:")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i}. {col} ({df[col].dtype})")

    print("\nDataset Head (first 5 rows):")
    print(df.head())

    print("\nMissing Values Count per Column:")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    print("\nChurn Distribution (Exited):")
    print(df["Exited"].value_counts(normalize=True).mul(100).round(2).astype(str) + " %")
    print("Counts:")
    print(df["Exited"].value_counts())


if __name__ == "__main__":
    main()
