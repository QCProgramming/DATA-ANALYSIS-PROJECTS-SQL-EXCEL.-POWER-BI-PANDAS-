# recommendations.py

def generate_recommendations(df):

    print("\nRECOMMENDATIONS")

    for column in df.columns:

        missing = df[column].isna().sum()

        if missing > 0:

            print(
                f"\n{column}"
            )

            print(
                f"Contains {missing} missing values."
            )

            print(
                "Recommended:"
            )

            print(
                "Review source system "
                "or apply imputation."
            )