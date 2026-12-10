def detect_column_types(df):

    print("\nCOLUMN TYPE ANALYSIS")

    for column in df.columns:

        dtype = df[column].dtype

        print(
            f"{column}: "
            f"{dtype}"
        )