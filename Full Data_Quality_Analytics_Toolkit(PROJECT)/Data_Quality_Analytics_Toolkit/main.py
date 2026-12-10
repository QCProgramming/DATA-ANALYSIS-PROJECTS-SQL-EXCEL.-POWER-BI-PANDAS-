from modules.import_data import import_data

from modules.website_import import scrape_table

from modules.project_logger import (
    project_log
)

from modules.full_analysis import (
    run_full_analysis
)


def load_data():

    while True:

        print("\n" + "=" * 50)

        print("SELECT DATA SOURCE")

        print("=" * 50)

        print("1. CSV File")

        print("2. Excel File")

        print("3. Website Table")

        print("0. Exit")

        choice = input(
            "\nSelection: "
        )

        if choice == "1":

            return import_data()

        elif choice == "2":

            return import_data()

        elif choice == "3":

            return scrape_table()

        elif choice == "0":

            return None

        else:

            print(
                "\nInvalid Selection."
            )


def main():

    print("=" * 60)

    print(
        "DATA QUALITY & ANALYTICS "
        "AUTOMATION TOOLKIT"
    )

    print("=" * 60)

    df = load_data()

    if df is None:

        print(
            "\nApplication Closed."
        )

        return

    project_log(
        "Data Imported"
    )

    run_full_analysis(df)

    project_log(
        "Full Analysis Complete"
    )

    print("\n" + "=" * 60)

    print(
        "ANALYSIS COMPLETE"
    )

    print("=" * 60)

    print(
        "\nReports, Charts, Exports "
        "and Logs have been generated."
    )

    input(
        "\nPress Enter To Exit..."
    )


if __name__ == "__main__":

    while True:

        try:

            main()

            break

        except Exception as error:

            print(
                "\nAPPLICATION ERROR"
            )

            print(
                f"\n{error}"
            )

            input(
                "\nPress Enter To Continue..."
            )