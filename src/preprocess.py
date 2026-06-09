def preprocess(df):

    print("\nChecking missing values...")
    print(df.isnull().sum())

    print("\nChecking duplicates...")
    print(df.duplicated().sum())

    df = df.drop_duplicates()

    return df