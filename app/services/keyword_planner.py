import requests
import os

SERP_API_KEY = os.getenv("SERP_API_KEY")

def keyword_planner(topic: str):
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_keyword_planner",
        "q": topic,
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    primary_keyword = topic
    secondary_keywords = []

    if "keyword_ideas" in data:
        for kw in data["keyword_ideas"][:5]:
            secondary_keywords.append(kw["text"])

    # fallback if API fails
    if not secondary_keywords:
        secondary_keywords = [
            f"{topic} guide",
            f"best {topic}",
            f"{topic} tips",
            f"{topic} strategies"
        ]

    return {
        "primary": primary_keyword,
        "secondary": secondary_keywords
    }