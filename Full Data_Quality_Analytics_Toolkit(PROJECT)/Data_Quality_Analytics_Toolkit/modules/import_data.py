"""
IMPORT DATA

Purpose:
Import a dataset from a file path
provided by the GUI.

Supported Formats:
- CSV
- XLSX
- XLS
- JSON
"""

import pandas as pd


def import_data(file_path):

    if not file_path:

        raise ValueError(
            "No file path provided."
        )

    file_path = file_path.lower()

    if file_path.endswith(".csv"):

        return pd.read_csv(file_path)

    elif (

        file_path.endswith(".xlsx")

        or

        file_path.endswith(".xls")

    ):

        return pd.read_excel(file_path)

    elif file_path.endswith(".json"):

        return pd.read_json(file_path)

    else:

        raise ValueError(

            "Unsupported File Type. "

            "Supported types are: "

            "CSV, XLSX, XLS and JSON."

        )