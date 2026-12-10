"""
VISUALIZER

Purpose:
Compatibility wrapper for
automatic chart generation.

No user interaction required.
"""

from modules.chart_generator import (
    generate_all_charts
)


def create_visualizations(df):

    print(
        "\nGENERATING VISUALIZATIONS"
    )

    generate_all_charts(df)

    print(
        "Visualization Complete."
    )

    return True