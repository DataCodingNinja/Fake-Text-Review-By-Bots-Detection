# data_gen.py
"""
Generate a synthetic labeled reviews dataset with simple behavioral features.
Writes: data/reviews.csv
Columns: id,user_id,product_id,text,rating,timestamp,account_age_days,user_review_count,label
label: 1 = fake, 0 = genuine
Adjust N for speed (default 2000).
"""
import os
import csv
import random
import time
from datetime import datetime, timedelta

OUTPUT_DIR = "data"
OUT_FILE = os.path.join(OUTPUT_DIR, "reviews.csv")
N = 2000  # reduce to e.g., 1000 for faster runs

PRODUCT_COUNT = 200
USER_COUNT = 1200

fake_phrases = [
    "best product ever", "highly recommend", "five stars", "amazing product",
    "works perfectly", "will buy again", "excellent", "love it", "100% recommend"
]
genuine_starts = [
    "I had trouble with", "After using for a week,", "The product is",
    "I expected more from", "Support helped me", "The feature that I liked is",
    "Not happy with", "Good value for", "It arrived late but"
]
short_fake_templates = [
    "Amazing! {}",
    "Perfect {}",
    "Five stars {}",
    "{} works great",
    "Love it {}"
]
genuine_templates = [
    "{}. I noticed that {}.",
    "I used this for {}, and it {}.",
    "The {} could be improved; {}.",
    "Good quality for the price when {}."
]

def rand_timestamp(start_days_ago=180):
    start = datetime.now() - timedelta(days=start_days_ago)
    rand = start + timedelta(seconds=random.randint(0, start_days_ago * 24 * 3600))
    return rand.isoformat(timespec='seconds')

def synth_fake_review():
    # fake reviews are often short, repetitive, extreme rating, new users
    template = random.choice(short_fake_templates + ["{}"])
    phrase = random.choice(fake_phrases)
    text = template.format(phrase)
    rating = random.choice([5]*85 + [4]*10 + [1]*5)
    return text, rating

def synth_genuine_review():
    template = random.choice(genuine_templates + ["{}"])
    slot = random.choice([
        "the battery life", "the login flow", "image upload", "checkout process",
        "notifications", "the UI", "search results", "the API integration", "customer support"
    ])
    second = random.choice([
        "worked fine", "was slow", "crashed occasionally", "was intuitive",
        "could be faster", "was confusing at first", "helpful", "unreliable"
    ])
    text = template.format(slot, second)
    rating = random.choice([5]*30 + [4]*35 + [3]*20 + [2]*10 + [1]*5)
    return text, rating

def generate_rows(n):
    rows = []
    # seed some "fake" users (new, many reviews with same phrase) to simulate bot patterns
    fake_user_ids = [f"u_fake_{i}" for i in range(1, 30)]
    genuine_user_ids = [f"u_{i}" for i in range(1, USER_COUNT)]
    product_ids = [f"p_{i}" for i in range(1, PRODUCT_COUNT+1)]

    for i in range(1, n+1):
        is_fake = random.random() < 0.15  # 15% fake
        if is_fake and random.random() < 0.6:
            # sometimes use fake user ids
            user_id = random.choice(fake_user_ids)
        else:
            user_id = random.choice(genuine_user_ids + fake_user_ids)

        product_id = random.choice(product_ids)
        timestamp = rand_timestamp(365)
        if is_fake:
            text, rating = synth_fake_review()
            # make fake accounts recent and low review count
            account_age_days = random.randint(0, 30)
            user_review_count = random.randint(1, 5)
        else:
            text, rating = synth_genuine_review()
            account_age_days = random.randint(30, 3650)
            user_review_count = random.randint(1, 200)

        rows.append({
            "id": i,
            "user_id": user_id,
            "product_id": product_id,
            "text": text,
            "rating": rating,
            "timestamp": timestamp,
            "account_age_days": account_age_days,
            "user_review_count": user_review_count,
            "label": 1 if is_fake else 0
        })
    return rows

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    rows = generate_rows(N)
    with open(OUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "id","user_id","product_id","text","rating","timestamp",
            "account_age_days","user_review_count","label"
        ])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Wrote {len(rows)} rows to {OUT_FILE}")

if __name__ == "__main__":
    main()
