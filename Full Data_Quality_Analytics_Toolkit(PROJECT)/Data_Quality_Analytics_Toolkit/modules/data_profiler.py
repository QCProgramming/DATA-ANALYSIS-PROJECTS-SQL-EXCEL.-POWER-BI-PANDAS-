# data_profiler.py

def profile_data(df):

    print("\nData Profiling Summary")

    print("-" * 40)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumns and Data Types:")

    print(df.dtypes)

    print("\nMissing Values:")

    print(df.isnull().sum())

    print("\nDuplicate Rows:")

    print(df.duplicated().sum())

    print("\nSummary Statistics:")

    print(df.describe(include="all"))