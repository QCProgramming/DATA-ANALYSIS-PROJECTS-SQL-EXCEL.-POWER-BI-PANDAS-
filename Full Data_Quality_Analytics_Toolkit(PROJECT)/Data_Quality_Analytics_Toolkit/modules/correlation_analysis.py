"""
CORRELATION ANALYSIS

Purpose:
Discover relationships
between numeric variables.

Range:

1.0 = strong positive

0.0 = no relationship

-1.0 = strong negative
"""


def correlation_report(df):

    print("\nCORRELATION REPORT")

    numeric_df = df.select_dtypes(
        include="number"
    )

    correlation_matrix = numeric_df.corr()

    print(correlation_matrix)