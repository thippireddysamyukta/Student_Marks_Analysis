import matplotlib.pyplot as plt

def subject_graph(df):

    subjects = [
        "math score",
        "reading score",
        "writing score"
    ]

    averages = df[subjects].mean()

    averages.plot(kind="bar")

    plt.title("Average Marks by Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    plt.tight_layout()
    plt.show()


def grade_graph(df):

    df["Grade"].value_counts().sort_index().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Grade Distribution")

    plt.ylabel("")
    plt.show()