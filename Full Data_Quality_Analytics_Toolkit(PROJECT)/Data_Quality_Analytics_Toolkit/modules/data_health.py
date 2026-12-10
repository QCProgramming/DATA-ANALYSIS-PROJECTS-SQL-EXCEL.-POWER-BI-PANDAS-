# data_health.py

def calculate_health_score(df):

    print("\nData Health Report:")

    total_cells = df.shape[0] * df.shape[1]

    missing_values = (
        df.isnull().sum().sum()
    )

    duplicate_rows = (
        df.duplicated().sum()
    )

    missing_percent = (
        missing_values / total_cells
    ) * 100

    duplicate_percent = (
        duplicate_rows / len(df)
    ) * 100

    score = 100

    score -= missing_percent

    score -= duplicate_percent

    if score < 0:

        score = 0

    print(
        f"\nHealth Score: "
        f"{score:.2f}/100"
    )

    print(
        f"Missing Values: "
        f"{missing_values}"
    )

    print(
        f"Duplicate Rows: "
        f"{duplicate_rows}"
    )

    print(
        f"Missing Percentage: "
        f"{missing_percent:.2f}%"
    )

    print(
        f"Duplicate Percentage: "
        f"{duplicate_percent:.2f}%"
    )

    return score