"""
COLUMN STRUCTURE REPORT

Purpose:
Create a PDF report describing
the dataset structure.
"""

import os

from reportlab.pdfgen import canvas


def create_column_report(df):

    os.makedirs(
        "reports",
        exist_ok=True
    )

    pdf = canvas.Canvas(
        "reports/column_report.pdf"
    )

    y = 800

    pdf.setFont(
        "Helvetica-Bold",
        18
    )

    pdf.drawString(
        50,
        y,
        "Dataset Structure Report"
    )

    y -= 40

    for column in df.columns:

        dtype = str(
            df[column].dtype
        )

        null_count = (
            df[column]
            .isnull()
            .sum()
        )

        unique_count = (
            df[column]
            .nunique()
        )

        sample_values = (
            df[column]
            .dropna()
            .head(3)
            .tolist()
        )

        pdf.setFont(
            "Helvetica-Bold",
            12
        )

        pdf.drawString(
            50,
            y,
            f"Column: {column}"
        )

        y -= 18

        pdf.setFont(
            "Helvetica",
            10
        )

        pdf.drawString(
            70,
            y,
            f"Type: {dtype}"
        )

        y -= 15

        pdf.drawString(
            70,
            y,
            f"Null Values: {null_count}"
        )

        y -= 15

        pdf.drawString(
            70,
            y,
            f"Unique Values: {unique_count}"
        )

        y -= 15

        pdf.drawString(
            70,
            y,
            f"Sample Values: {sample_values}"
        )

        y -= 30

        if y < 100:

            pdf.showPage()

            y = 800

    pdf.save()

    print(
        "\nColumn Report Generated:"
    )

    print(
        "reports/column_report.pdf"
    )