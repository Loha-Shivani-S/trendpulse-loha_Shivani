"""
TrendPulse Task 3 — Analysis with Pandas & NumPy
Loads clean CSV, computes statistics, adds new columns, and saves analysed CSV.
"""

import pandas as pd
import numpy as np


def main():
    # Step 1: Load and explore the data
    df = pd.read_csv("data/trends_clean.csv")
    print(f"Loaded data: {df.shape}\n")

    print("First 5 rows:")
    print(df.head())
    print()

    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()
    print(f"Average score   : {avg_score:,.0f}")
    print(f"Average comments: {avg_comments:,.0f}")

    # Step 2: NumPy statistics
    scores = df["score"].to_numpy()

    print("\n--- NumPy Stats ---")
    print(f"Mean score   : {np.mean(scores):,.0f}")
    print(f"Median score : {np.median(scores):,.0f}")
    print(f"Std deviation: {np.std(scores):,.0f}")
    print(f"Max score    : {np.max(scores):,}")
    print(f"Min score    : {np.min(scores):,}")

    # Category with the most stories
    top_category = df["category"].value_counts().idxmax()
    top_count = df["category"].value_counts().max()
    print(f"\nMost stories in: {top_category} ({top_count} stories)")

    # Story with the most comments
    most_commented_idx = df["num_comments"].idxmax()
    most_commented = df.loc[most_commented_idx]
    print(f'\nMost commented story: "{most_commented["title"]}" — {most_commented["num_comments"]:,} comments')

    # Step 3: Add new columns
    # engagement = num_comments / (score + 1)
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # is_popular = True if score > average score
    df["is_popular"] = df["score"] > avg_score

    # Step 4: Save the result
    output_file = "data/trends_analysed.csv"
    df.to_csv(output_file, index=False)
    print(f"\nSaved to {output_file}")


if __name__ == "__main__":
    main()
