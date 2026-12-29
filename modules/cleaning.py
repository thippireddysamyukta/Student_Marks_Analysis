def clean_dataset(df):

    # Remove duplicate records
    df = df.drop_duplicates()

    # Fill missing numerical values
    for column in df.select_dtypes(include="number").columns:
        df[column] = df[column].fillna(
            df[column].median()
        )

    # Fill missing text values
    for column in df.select_dtypes(include="object").columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna(
                df[column].mode()[0]
            )

    return df