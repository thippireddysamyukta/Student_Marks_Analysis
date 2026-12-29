def calculate_marks(df):

    subjects = [
        "math score",
        "reading score",
        "writing score"
    ]

    df["Total Marks"] = df[subjects].sum(axis=1)

    df["Average Marks"] = df[subjects].mean(axis=1)

    return df