"""
EXPORT REPORT

Purpose:
Automatically save cleaned data
without requiring user input.
"""

import os


def export_clean_data(df):

    print("\nEXPORTING CLEAN DATA")
    print("-" * 40)

    os.makedirs(
        "exports",
        exist_ok=True
    )

    file_path = (
        "exports/clean_data.csv"
    )

    df.to_csv(

        file_path,

        index=False

    )

    print(
        f"Export Saved:"
    )

    print(
        file_path
    )

    return file_path