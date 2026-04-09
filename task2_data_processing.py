"""
TrendPulse Task 2 — Clean the Data & Save as CSV
Loads the JSON from Task 1, removes duplicates/nulls/low scores, and saves clean CSV.
"""

import pandas as pd
import glob
import os


def find_latest_json():
    """Find the most recent trends JSON file in the data/ folder."""
    files = glob.glob("data/trends_*.json")
    if not files:
        print("No JSON files found in data/ folder. Run Task 1 first.")
        return None
    # Sort by filename (date-based) and return the latest
    return sorted(files)[-1]


def main():
    # Step 1: Load the JSON file into a DataFrame
    json_file = find_latest_json()
    if not json_file:
        return

    df = pd.read_json(json_file)
    print(f"Loaded {len(df)} stories from {json_file}\n")

    # Step 2: Clean the data

    # Remove duplicate stories based on post_id
    before = len(df)
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # Drop rows where post_id, title, or score is missing
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # Ensure correct data types for score and num_comments
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # Remove stories with score less than 5
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    # Strip extra whitespace from titles
    df["title"] = df["title"].str.strip()

    # Step 3: Save as CSV
    os.makedirs("data", exist_ok=True)
    output_file = "data/trends_clean.csv"
    df.to_csv(output_file, index=False)
    print(f"\nSaved {len(df)} rows to {output_file}")

    # Print category summary
    print("\nStories per category:")
    category_counts = df["category"].value_counts()
    for cat, count in category_counts.items():
        print(f"  {cat:<16}{count}")


if __name__ == "__main__":
    main()
