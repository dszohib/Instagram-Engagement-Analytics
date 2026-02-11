import pandas as pd
import os

RAW_PATH = "data/raw/instagram_posts.csv"
OUTPUT_PATH = "outputs/cleaned_instagram_data.csv"

def clean_data():
    df = pd.read_csv(RAW_PATH)

    df["posted_date"] = pd.to_datetime(df["posted_date"])

    # Add useful time features
    df["day"] = df["posted_date"].dt.day_name()
    df["month"] = df["posted_date"].dt.month_name()
    df["hour"] = df["posted_date"].dt.hour

    # Engagement Rate
    df["engagement"] = df["likes"] + df["comments"] + df["shares"] + df["saves"]
    df["engagement_rate"] = (df["engagement"] / df["followers_at_post"]) * 100

    # Replace extreme outliers engagement_rate
    df["engagement_rate"] = df["engagement_rate"].clip(0, 100)

    os.makedirs("outputs", exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("✅ Data cleaned successfully!")
    print("📍 Saved at:", OUTPUT_PATH)
    print(df.head())


if __name__ == "__main__":
    clean_data()
