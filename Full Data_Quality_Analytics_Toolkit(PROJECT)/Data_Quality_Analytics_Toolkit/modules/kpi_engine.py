"""
KPI ENGINE

Purpose:
Generate business metrics automatically
from numeric columns.
"""


def generate_kpis(df):

    print("\nKEY PERFORMANCE INDICATORS")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        print("\n" + "-" * 40)

        print(
            f"KPI: {column}"
        )

        print(
            f"Total: "
            f"{df[column].sum():,.2f}"
        )

        print(
            f"Average: "
            f"{df[column].mean():,.2f}"
        )

        print(
            f"Maximum: "
            f"{df[column].max():,.2f}"
        )

        print(
            f"Minimum: "
            f"{df[column].min():,.2f}"
        )