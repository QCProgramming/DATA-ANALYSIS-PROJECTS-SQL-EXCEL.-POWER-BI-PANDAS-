# executive_summary.py

def executive_summary(df):

    print("\nEXECUTIVE SUMMARY")

    print("-" * 40)

    print(
        f"Dataset contains "
        f"{df.shape[0]} rows "
        f"and "
        f"{df.shape[1]} columns."
    )

    print(
        f"Total missing values: "
        f"{df.isnull().sum().sum()}"
    )

    print(
        f"Duplicate rows: "
        f"{df.duplicated().sum()}"
    )

    print(
        "\nDataset successfully "
        "evaluated for quality, "
        "outliers, and relationships."
    )