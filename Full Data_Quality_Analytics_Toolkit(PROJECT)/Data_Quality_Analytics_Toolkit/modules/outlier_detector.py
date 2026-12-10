"""
OUTLIER DETECTOR

Purpose:
Identify unusual values that may skew analysis.

Example:
Most salaries = $40k-$90k

One salary = $2,000,000

This is likely an outlier.

Method Used:
IQR (Interquartile Range)

Why?
Because it's commonly used in analytics
and works well for most business datasets.
"""


def detect_outliers(df):

    print("\nOUTLIER REPORT")
    print("-" * 40)

    # Select only numeric columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    # Loop through every numeric column
    for column in numeric_columns:

        # First quartile (25%)
        q1 = df[column].quantile(0.25)

        # Third quartile (75%)
        q3 = df[column].quantile(0.75)

        # Interquartile Range
        iqr = q3 - q1

        # Outlier boundaries
        lower_bound = q1 - (1.5 * iqr)

        upper_bound = q3 + (1.5 * iqr)

        # Rows outside accepted range
        outliers = df[
            (df[column] < lower_bound)
            |
            (df[column] > upper_bound)
        ]

        print(f"\nColumn: {column}")

        print(
            f"Outliers Found: "
            f"{len(outliers)}"
        )

        if len(outliers) > 0:

            print(
                f"Min Outlier: "
                f"{outliers[column].min()}"
            )

            print(
                f"Max Outlier: "
                f"{outliers[column].max()}"
            )

    print("\nOutlier scan complete.")