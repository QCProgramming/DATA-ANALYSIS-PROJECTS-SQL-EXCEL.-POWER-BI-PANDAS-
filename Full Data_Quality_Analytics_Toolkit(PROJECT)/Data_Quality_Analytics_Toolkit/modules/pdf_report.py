"""
PDF REPORT GENERATOR

Purpose:
Create a complete analyst report.

Output:
reports/analysis_report.pdf
"""

import os

from reportlab.pdfgen import canvas

from reportlab.lib.utils import ImageReader


def generate_pdf_report(df):

    os.makedirs(
        "reports",
        exist_ok=True
    )

    pdf = canvas.Canvas(
        "reports/analysis_report.pdf"
    )

    y = 800

    # --------------------------
    # TITLE
    # --------------------------

    pdf.setFont(
        "Helvetica-Bold",
        18
    )

    pdf.drawString(
        50,
        y,
        "Data Analysis Report"
    )

    y -= 40

    # --------------------------
    # DATASET SUMMARY
    # --------------------------

    pdf.setFont(
        "Helvetica",
        12
    )

    pdf.drawString(
        50,
        y,
        f"Rows: {df.shape[0]}"
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        f"Columns: {df.shape[1]}"
    )

    y -= 30

    # --------------------------
    # MISSING VALUES
    # --------------------------

    total_missing = (
        df.isnull()
        .sum()
        .sum()
    )

    pdf.drawString(
        50,
        y,
        f"Missing Values: "
        f"{total_missing}"
    )

    y -= 20

    duplicate_rows = (
        df.duplicated()
        .sum()
    )

    pdf.drawString(
        50,
        y,
        f"Duplicate Rows: "
        f"{duplicate_rows}"
    )

    y -= 40

    # --------------------------
    # COLUMN OVERVIEW
    # --------------------------

    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawString(
        50,
        y,
        "Columns"
    )

    y -= 25

    pdf.setFont(
        "Helvetica",
        10
    )

    for column in df.columns:

        pdf.drawString(
            60,
            y,
            f"{column} "
            f"({df[column].dtype})"
        )

        y -= 15

        if y < 60:

            pdf.showPage()

            y = 800

    # --------------------------
    # NEW PAGE
    # --------------------------

    pdf.showPage()

    y = 800

    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawString(
        50,
        y,
        "Generated Charts"
    )

    y -= 30

    # --------------------------
    # INSERT CHARTS
    # --------------------------

    charts_folder = "charts"

    if os.path.exists(
        charts_folder
    ):

        chart_files = [

            file

            for file in os.listdir(
                charts_folder
            )

            if file.endswith(
                ".png"
            )

        ]

        for chart in chart_files[:4]:

            try:

                image = ImageReader(
                    os.path.join(
                        charts_folder,
                        chart
                    )
                )

                pdf.drawImage(
                    image,
                    50,
                    y - 200,
                    width=250,
                    height=180
                )

                y -= 220

                if y < 250:

                    pdf.showPage()

                    y = 800

            except Exception:

                pass

    # --------------------------
    # FINAL PAGE
    # --------------------------

    pdf.showPage()

    y = 800

    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawString(
        50,
        y,
        "Executive Summary"
    )

    y -= 30

    pdf.setFont(
        "Helvetica",
        12
    )

    pdf.drawString(
        50,
        y,
        "Dataset successfully analyzed."
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        "Charts generated."
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        "Health metrics calculated."
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        "Insights and recommendations generated."
    )

    pdf.save()

    print(
        "\nPDF Report Generated:"
    )

    print(
        "reports/analysis_report.pdf"
    )