# data_validator.py

def validate_data(df):

    print("\nData Validation Summary:")

    for column in df.columns:

        missing_count = df[column].isna().sum()

        duplicate_count = df[column].duplicated().sum()

        print("\n---------")
        print(f"Column: {column}")
        print("---------")

        print(f"Missing Values: {missing_count}")
        print(f"Duplicate Values: {duplicate_count}")

    return df