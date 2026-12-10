"""
INSIGHT GENERATOR

Purpose:
Give a quick business summary.

A data analyst should never stop at:

"Here's the data."

Instead:

"What does the data mean?"
"""


def generate_insights(df):

    print("\nKEY INSIGHTS")
    print("-" * 40)

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        print(f"\nColumn: {column}")

        print(
            f"Mean: {df[column].mean():.2f}"
        )

        print(
            f"Median: {df[column].median():.2f}"
        )

        print(
            f"Min: {df[column].min()}"
        )

        print(
            f"Max: {df[column].max()}"
        )

        print(
            f"Standard Deviation: "
            f"{df[column].std():.2f}"
        )

        """
        Standard deviation tells us
        how spread out values are.

        Large number =
        high variability.

        Small number =
        values stay close
        to the average.
        """