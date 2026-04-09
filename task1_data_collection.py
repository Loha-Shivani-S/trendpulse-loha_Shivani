"""
TrendPulse Task 1 — Fetch Data from HackerNews API
Fetches top 500 stories, categorizes them by keywords, and saves to JSON.
"""

import requests
import json
import os
import time
from datetime import datetime
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Define category keywords for matching story titles
CATEGORY_KEYWORDS = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"],
}

# Common headers to identify our script to the API
HEADERS = {"User-Agent": "TrendPulse/1.0"}


def fetch_top_story_ids(limit=500):
    """Fetch the top story IDs from HackerNews API, limited to `limit` IDs."""
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=HEADERS, timeout=10, verify=False)
            response.raise_for_status()
            story_ids = response.json()
            return story_ids[:limit]  # Only take the first 500
        except requests.RequestException as e:
            print(f"Error fetching top stories (attempt {attempt + 1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print("Max retries exceeded for top stories.")
                return []


def fetch_story_details(story_id):
    """Fetch details for a single story by its ID."""
    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=HEADERS, timeout=10, verify=False)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching story {story_id} (attempt {attempt + 1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print(f"Max retries exceeded for story {story_id}.")
                return None


def assign_category(title):
    """Assign a category to a story based on keyword matching in its title."""
    title_lower = title.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None  # No category matched


def extract_story_fields(story, category):
    """Extract the required fields from a story object."""
    return {
        "post_id": story.get("id"),
        "title": story.get("title", ""),
        "category": category,
        "score": story.get("score", 0),
        "num_comments": story.get("descendants", 0),
        "author": story.get("by", ""),
        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def main():
    # Step 1: Fetch the top 500 story IDs
    print("Fetching top story IDs...")
    story_ids = fetch_top_story_ids(500)
    print(f"Retrieved {len(story_ids)} story IDs.")

    # Step 2: Fetch each story's details and categorize
    print("Fetching story details and categorizing...")
    all_stories = []  # Will hold all fetched story objects
    for sid in story_ids:
        story = fetch_story_details(sid)
        if story and story.get("title"):
            all_stories.append(story)

    # Step 3: Group stories by category, collecting up to 25 per category
    collected = []
    for category in CATEGORY_KEYWORDS:
        count = 0
        for story in all_stories:
            if count >= 25:
                break
            # Check if this story matches the current category
            if assign_category(story.get("title", "")) == category:
                collected.append(extract_story_fields(story, category))
                count += 1
        print(f"  {category}: {count} stories collected")
        # Wait 2 seconds between each category as required
        time.sleep(2)

    # Step 4: Save to JSON file in data/ folder
    os.makedirs("data", exist_ok=True)
    today = datetime.now().strftime("%Y%m%d")
    filename = f"data/trends_{today}.json"

    with open(filename, "w") as f:
        json.dump(collected, f, indent=2)

    print(f"\nCollected {len(collected)} stories. Saved to {filename}")


if __name__ == "__main__":
    main()
