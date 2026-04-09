"""
TrendPulse Task 4 — Visualizations
Loads analysed CSV and creates 3 charts + a combined dashboard using Matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os


def main():
    # Step 1: Setup — load data and create outputs folder
    df = pd.read_csv("data/trends_analysed.csv")
    os.makedirs("outputs", exist_ok=True)
    print(f"Loaded {len(df)} stories for visualization.")

    # Step 2: Chart 1 — Top 10 Stories by Score (horizontal bar chart)
    top10 = df.nlargest(10, "score").sort_values("score")
    # Shorten titles longer than 50 characters
    short_titles = top10["title"].apply(lambda t: t[:47] + "..." if len(str(t)) > 50 else t)

    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.barh(short_titles, top10["score"], color="steelblue")
    ax1.set_xlabel("Score")
    ax1.set_ylabel("Story Title")
    ax1.set_title("Top 10 Stories by Score")
    plt.tight_layout()
    plt.savefig("outputs/chart1_top_stories.png", dpi=150)
    print("Saved outputs/chart1_top_stories.png")
    plt.close()

    # Step 3: Chart 2 — Stories per Category (bar chart)
    cat_counts = df["category"].value_counts()
    colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"]

    fig2, ax2 = plt.subplots(figsize=(8, 5))
    ax2.bar(cat_counts.index, cat_counts.values, color=colors[:len(cat_counts)])
    ax2.set_xlabel("Category")
    ax2.set_ylabel("Number of Stories")
    ax2.set_title("Stories per Category")
    plt.tight_layout()
    plt.savefig("outputs/chart2_categories.png", dpi=150)
    print("Saved outputs/chart2_categories.png")
    plt.close()

    # Step 4: Chart 3 — Score vs Comments scatter plot
    fig3, ax3 = plt.subplots(figsize=(8, 6))
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    ax3.scatter(not_popular["score"], not_popular["num_comments"],
                color="gray", alpha=0.6, label="Not Popular", s=30)
    ax3.scatter(popular["score"], popular["num_comments"],
                color="red", alpha=0.7, label="Popular", s=50)
    ax3.set_xlabel("Score")
    ax3.set_ylabel("Number of Comments")
    ax3.set_title("Score vs Comments")
    ax3.legend()
    plt.tight_layout()
    plt.savefig("outputs/chart3_scatter.png", dpi=150)
    print("Saved outputs/chart3_scatter.png")
    plt.close()

    # Bonus: Combined Dashboard
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle("TrendPulse Dashboard", fontsize=18, fontweight="bold")

    # Top-left: Top 10 stories
    axes[0, 0].barh(short_titles, top10["score"], color="steelblue")
    axes[0, 0].set_title("Top 10 Stories by Score")
    axes[0, 0].set_xlabel("Score")

    # Top-right: Stories per category
    axes[0, 1].bar(cat_counts.index, cat_counts.values, color=colors[:len(cat_counts)])
    axes[0, 1].set_title("Stories per Category")
    axes[0, 1].set_ylabel("Count")
    axes[0, 1].tick_params(axis="x", rotation=15)

    # Bottom-left: Scatter plot
    axes[1, 0].scatter(not_popular["score"], not_popular["num_comments"],
                       color="gray", alpha=0.6, label="Not Popular", s=30)
    axes[1, 0].scatter(popular["score"], popular["num_comments"],
                       color="red", alpha=0.7, label="Popular", s=50)
    axes[1, 0].set_title("Score vs Comments")
    axes[1, 0].set_xlabel("Score")
    axes[1, 0].set_ylabel("Comments")
    axes[1, 0].legend()

    # Bottom-right: Summary text
    axes[1, 1].axis("off")
    summary = (
        f"Total Stories: {len(df)}\n"
        f"Avg Score: {df['score'].mean():,.0f}\n"
        f"Avg Comments: {df['num_comments'].mean():,.0f}\n"
        f"Most Popular Category: {cat_counts.idxmax()}\n"
        f"Highest Score: {df['score'].max():,}"
    )
    axes[1, 1].text(0.5, 0.5, summary, transform=axes[1, 1].transAxes,
                    fontsize=14, va="center", ha="center",
                    bbox=dict(boxstyle="round", facecolor="lightyellow"))
    axes[1, 1].set_title("Summary")

    plt.tight_layout()
    plt.savefig("outputs/dashboard.png", dpi=150)
    print("Saved outputs/dashboard.png")
    plt.close()

    print("\nAll visualizations complete!")


if __name__ == "__main__":
    main()
