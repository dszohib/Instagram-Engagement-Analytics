import pandas as pd
import random
from datetime import datetime, timedelta
import os

def generate_instagram_data(n=1000):
    random.seed(42)

    post_types = ["Reel", "Carousel", "Image", "Story"]
    categories = ["Fitness", "Travel", "Food", "Tech", "Fashion", "Motivation", "Lifestyle"]

    base_date = datetime.now() - timedelta(days=365)

    data = []

    for i in range(n):
        post_id = i + 1
        post_type = random.choice(post_types)
        category = random.choice(categories)

        posted_date = base_date + timedelta(days=random.randint(0, 365),
                                           hours=random.randint(0, 23),
                                           minutes=random.randint(0, 59))

        followers = random.randint(500, 200000)

        # likes/comments vary by post type
        if post_type == "Reel":
            likes = random.randint(500, 25000)
            comments = random.randint(20, 2000)
            shares = random.randint(10, 1500)
            saves = random.randint(30, 3000)
        elif post_type == "Carousel":
            likes = random.randint(300, 18000)
            comments = random.randint(10, 1500)
            shares = random.randint(5, 900)
            saves = random.randint(20, 2000)
        elif post_type == "Image":
            likes = random.randint(200, 12000)
            comments = random.randint(5, 1000)
            shares = random.randint(1, 600)
            saves = random.randint(5, 1500)
        else:  # Story
            likes = random.randint(50, 4000)
            comments = random.randint(0, 200)
            shares = random.randint(0, 100)
            saves = random.randint(0, 300)

        reach = int(likes * random.uniform(2.5, 6.5))
        impressions = int(reach * random.uniform(1.1, 1.8))

        caption_length = random.randint(20, 300)

        data.append({
            "post_id": post_id,
            "post_type": post_type,
            "category": category,
            "posted_date": posted_date,
            "followers_at_post": followers,
            "likes": likes,
            "comments": comments,
            "shares": shares,
            "saves": saves,
            "reach": reach,
            "impressions": impressions,
            "caption_length": caption_length
        })

    return pd.DataFrame(data)


def main():
    df = generate_instagram_data(n=1500)

    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/instagram_posts.csv", index=False)

    print("✅ Dataset generated successfully!")
    print("📍 Saved at: data/raw/instagram_posts.csv")
    print(df.head())


if __name__ == "__main__":
    main()
