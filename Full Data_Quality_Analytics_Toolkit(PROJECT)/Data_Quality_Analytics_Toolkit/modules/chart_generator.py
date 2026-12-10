"""
AUTOMATIC CHART GENERATOR

Purpose:
Analyze dataset structure and create
only useful visualizations.

Generated Outputs:

- Histograms
- Boxplots
- Bar Charts
- Correlation Heatmap
- Chart Report
"""

import os

import matplotlib.pyplot as plt

import seaborn as sns

import pandas as pd


def generate_all_charts(df):

    os.makedirs(
        "charts",
        exist_ok=True
    )

    report_lines = []

    report_lines.append(
        "AUTOMATIC CHART REPORT\n"
    )

    report_lines.append(
        "=" * 50 + "\n"
    )

    numeric_columns = []

    categorical_columns = []

    date_columns = []

    identifier_columns = []

    # ----------------------------
    # COLUMN CLASSIFICATION
    # ----------------------------

    for column in df.columns:

        unique_count = (
            df[column]
            .nunique()
        )

        total_rows = len(df)

        dtype = str(
            df[column].dtype
        ).lower()

        column_name = (
            column.lower()
        )

        # Identifier Detection

        if (
            "id" in column_name
            or unique_count
            > total_rows * 0.90
        ):

            identifier_columns.append(
                column
            )

            report_lines.append(
                f"{column}: Identifier\n"
            )

        # Date Detection

        elif (
            "date" in column_name
            or "time" in column_name
        ):

            date_columns.append(
                column
            )

            report_lines.append(
                f"{column}: Date Column\n"
            )

        # Numeric Detection

        elif (
            "int" in dtype
            or "float" in dtype
        ):

            numeric_columns.append(
                column
            )

            report_lines.append(
                f"{column}: Numeric Measure\n"
            )

        else:

            categorical_columns.append(
                column
            )

            report_lines.append(
                f"{column}: Category\n"
            )

    # ----------------------------
    # NUMERIC CHARTS
    # ----------------------------

    for column in numeric_columns:

        try:

            plt.figure(
                figsize=(10, 6)
            )

            plt.hist(
                df[column]
                .dropna(),
                bins=20
            )

            plt.title(
                f"{column} Distribution"
            )

            plt.xlabel(column)

            plt.ylabel(
                "Frequency"
            )

            plt.tight_layout()

            plt.savefig(
                f"charts/{column}_histogram.png"
            )

            plt.close()

            report_lines.append(
                f"{column}: Histogram Created\n"
            )

        except Exception:

            pass

        try:

            plt.figure(
                figsize=(10, 4)
            )

            sns.boxplot(
                x=df[column]
            )

            plt.title(
                f"{column} Boxplot"
            )

            plt.tight_layout()

            plt.savefig(
                f"charts/{column}_boxplot.png"
            )

            plt.close()

            report_lines.append(
                f"{column}: Boxplot Created\n"
            )

        except Exception:

            pass

    # ----------------------------
    # CATEGORICAL CHARTS
    # ----------------------------

    for column in categorical_columns:

        try:

            value_counts = (
                df[column]
                .value_counts()
                .head(10)
            )

            plt.figure(
                figsize=(10, 6)
            )

            value_counts.plot(
                kind="bar"
            )

            plt.title(
                f"{column} Top Values"
            )

            plt.tight_layout()

            plt.savefig(
                f"charts/{column}_bar_chart.png"
            )

            plt.close()

            report_lines.append(
                f"{column}: Bar Chart Created\n"
            )

        except Exception:

            pass

    # ----------------------------
    # DATE CHARTS
    # ----------------------------

    for column in date_columns:

        report_lines.append(
            f"{column}: Date Field Detected\n"
        )

    # ----------------------------
    # HEATMAP
    # ----------------------------

    if len(numeric_columns) > 1:

        try:

            correlation = (
                df[numeric_columns]
                .corr()
            )

            plt.figure(
                figsize=(12, 8)
            )

            sns.heatmap(
                correlation,
                annot=True,
                cmap="coolwarm"
            )

            plt.title(
                "Correlation Heatmap"
            )

            plt.tight_layout()

            plt.savefig(
                "charts/correlation_heatmap.png"
            )

            plt.close()

            report_lines.append(
                "Correlation Heatmap Created\n"
            )

        except Exception:

            pass

    # ----------------------------
    # SAVE CHART REPORT
    # ----------------------------

    with open(
        "charts/chart_report.txt",
        "w"
    ) as file:

        file.writelines(
            report_lines
        )

    print(
        "\nCharts Generated Successfully."
    )

    print(
        "Chart Report Created."
    )