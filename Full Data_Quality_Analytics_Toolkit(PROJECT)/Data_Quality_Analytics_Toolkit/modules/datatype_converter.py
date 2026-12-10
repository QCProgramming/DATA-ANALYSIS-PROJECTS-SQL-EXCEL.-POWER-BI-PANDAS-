"""
DATATYPE CONVERTER

Purpose:
Convert string numbers
into numeric data types.
"""

import pandas as pd


def convert_data_types(df):

    print(
        "\nCONVERTING DATA TYPES"
    )

    for column in df.columns:

        try:

            converted = pd.to_numeric(

                df[column],

                errors="coerce"

            )

            valid_values = (

                converted.notna()

                .sum()

            )

            if valid_values > (

                len(df) * 0.70

            ):

                df[column] = converted

                print(

                    f"{column}: "

                    "Converted"

                )

        except Exception:

            pass

    return df