import os
from app.prompts.blog_prompt import get_blog_prompt
from app.services.keyword_planner import keyword_planner
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_blog(topic: str, word_count: int | None = None):

    keywords = keyword_planner(topic)

    primary_keyword = keywords["primary"]
    secondary_keywords = keywords["secondary"]

    prompt = get_blog_prompt(
        topic,
        primary_keyword,
        secondary_keywords,
        word_count
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": """
You are a senior SEO blog strategist.

Strict Rules:
- No abusive language.
- No hate speech.
- No vulgar content.
- No illegal promotion.
- No political propaganda.
- No fake statistics.
- Keep tone professional and brand-safe.
- Do not use markdown symbols like * or #.
- Return output in clean plain text format.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content


def revise_blog(draft: str, feedback: str):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": """
You are a professional SEO blog editor.

Rules:
- Maintain professional tone.
- Do not add abusive or inappropriate content.
- Do not use markdown symbols (*, #).
- Rewrite the entire blog cleanly.
- Keep structure intact (H1, H2, H3 formatting).
- Return plain text only.
"""
            },
            {
                "role": "user",
                "content": f"""
Here is the current blog draft:

{draft}

User requested changes:
{feedback}

Rewrite the FULL blog incorporating all requested changes.
Do not partially edit.
Return the complete rewritten blog.
"""
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content