"""
DATA CLEANER

Purpose:
Automatically clean datasets
without requiring user input.
"""


def clean_data(df):

    print("\nDATA CLEANING")
    print("-" * 40)

    # Remove duplicate rows

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(
        f"Duplicates Removed: "
        f"{before - after}"
    )

    # Fill numeric missing values

    numeric_columns = (
        df.select_dtypes(
            include="number"
        ).columns
    )

    for column in numeric_columns:

        try:

            median_value = (
                df[column]
                .median()
            )

            df[column] = (
                df[column]
                .fillna(
                    median_value
                )
            )

        except Exception:

            pass

    # Fill text missing values

    text_columns = (
        df.select_dtypes(
            include="object"
        ).columns
    )

    for column in text_columns:

        try:

            df[column] = (
                df[column]
                .fillna(
                    "UNKNOWN"
                )
            )

        except Exception:

            pass

    print(
        "Missing Values Filled."
    )

    print(
        "Data Cleaning Complete."
    )

    return df