"""
WEBSITE IMPORT MODULE

Purpose:
Import tabular data from:

1. HTML Tables
2. Direct CSV URLs
"""

import pandas as pd


def scrape_table(url):

    print("\nWEBSITE DATA IMPORT")

    try:

        # CSV URL

        if url.lower().endswith(".csv"):

            print(
                "Loading CSV URL..."
            )

            return pd.read_csv(url)

        # HTML TABLE URL

        tables = pd.read_html(url)

        if not tables:

            raise Exception(
                "No tables found."
            )

        selected_table = max(

            tables,

            key=lambda t: t.shape[0]

        )

        print(

            f"Found {len(tables)} tables."

        )

        return selected_table

    except Exception as error:

        print(
            f"Website Import Failed: "
            f"{error}"
        )

        return None