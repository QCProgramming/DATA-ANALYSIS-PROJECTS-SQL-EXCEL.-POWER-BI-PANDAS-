"""
DATA LOADER

Purpose:
Load any supported file type.
"""

import pandas as pd


def load_file(file_path):

    if file_path.lower().endswith(".csv"):

        return pd.read_csv(
            file_path
        )

    elif (

        file_path.lower().endswith(
            ".xlsx"
        )

        or

        file_path.lower().endswith(
            ".xls"
        )

    ):

        return pd.read_excel(
            file_path
        )

    elif file_path.lower().endswith(
        ".json"
    ):

        return pd.read_json(
            file_path
        )

    else:

        raise ValueError(
            "Unsupported File Type"
        )