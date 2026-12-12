"""
Cyber-Phoenix Dataset Preparation & Validation Script
Preprocesses seed recruitment postings and validates augmented training records
used to fine-tune the scam detection model on Adaption Labs.
"""

import pandas as pd


def summarize_dataset(csv_path: str) -> None:
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df):,} recruitment records from {csv_path}")
    print("Columns:", list(df.columns))

    if "label" in df.columns:
        print("\nClass Distribution:")
        print(df["label"].value_counts())


if __name__ == "__main__":
    # Example usage with local dataset export
    # summarize_dataset("data/job_fraud_risk_assessment.csv")
    print("Cyber-Phoenix dataset pipeline ready.")
