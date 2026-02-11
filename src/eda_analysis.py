import pandas as pd

DATA_PATH = "outputs/cleaned_instagram_data.csv"

def run_eda():
    df = pd.read_csv(DATA_PATH)

    print("\n📌 BASIC INFO")
    print(df.info())

    print("\n📌 SUMMARY STATS")
    print(df.describe())

    print("\n📌 TOP POST TYPES BY AVG ENGAGEMENT RATE")
    print(df.groupby("post_type")["engagement_rate"].mean().sort_values(ascending=False))

    print("\n📌 TOP CATEGORIES BY AVG ENGAGEMENT RATE")
    print(df.groupby("category")["engagement_rate"].mean().sort_values(ascending=False))

    print("\n📌 BEST HOURS TO POST")
    print(df.groupby("hour")["engagement_rate"].mean().sort_values(ascending=False).head(10))

    print("\n📌 BEST DAYS TO POST")
    print(df.groupby("day")["engagement_rate"].mean().sort_values(ascending=False))

    print("\n✅ EDA Completed Successfully!")


if __name__ == "__main__":
    run_eda()
