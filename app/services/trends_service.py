import requests
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_KEY)


def get_trending_topics(keyword: str):

    if not API_KEY:
        return ["NEWS_API_KEY missing"]

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": keyword,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 15,
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return [response.text]

    articles = response.json().get("articles", [])

    headlines = [
        article["title"]
        for article in articles
        if article.get("title")
        and article.get("source", {}).get("name") not in ["Pypi.org"]
    ]

    if not headlines:
        return ["No relevant topics found"]

    # Send to GPT to clean and convert to blog topics
    prompt = f"""
    Based on these news headlines about {keyword},
    Give me 5 trending blog topics.
    Return them as a simple numbered list.
    Do not include explanations.
    Generate me as simple headers. no need to use * or # and anything else. just proper simple numbered list of 5 topics. 

    Headlines:
    {headlines}
    """

    gpt_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    topics = gpt_response.choices[0].message.content.split("\n")

    clean_topics = [t.strip("- ").strip() for t in topics if t.strip()]

    return clean_topics[:5]
