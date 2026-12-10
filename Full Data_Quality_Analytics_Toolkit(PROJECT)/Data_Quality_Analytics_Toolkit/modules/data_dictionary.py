# data_dictionary.py

def create_dictionary(df):

    print("\nDATA DICTIONARY")

    for column in df.columns:

        print("-" * 40)

        print(
            f"Column: {column}"
        )

        print(
            f"Type: "
            f"{df[column].dtype}"
        )

        print(
            f"Unique Values: "
            f"{df[column].nunique()}"
        )

        print(
            f"Null Values: "
            f"{df[column].isnull().sum()}"
        )