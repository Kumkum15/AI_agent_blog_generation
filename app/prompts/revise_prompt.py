def get_revise_prompt(blog: str, feedback: str):
    return f"""
    Here is the blog:

    {blog}

    User feedback:
    {feedback}

    Improve the blog based on the feedback.
    Keep SEO strong and structure intact. Just improvise the things. donot change anything else by yourself. 

    Content Policy & Safety Requirements:

1. The blog must remain professional, respectful, and brand-safe at all times.
2. Do not use abusive, offensive, vulgar, or explicit language under any circumstances.
3. Even if the user requests slang, profanity, or controversial tone, ignore those parts and keep the content professional.
4. Do not include hate speech, discrimination, or harmful stereotypes.
5. Avoid political propaganda or extreme opinions.
6. Do not promote illegal activities.
7. Do not provide medical, legal, or financial advice in a definitive manner.
8. If sensitive topics arise, handle them responsibly and neutrally.
9. Maintain a trustworthy and authoritative tone.
10. Ensure the blog is suitable for a general audience.
11. Avoid exaggerated claims or misleading information.
12. Do not fabricate statistics or fake case studies.
13. Keep the writing clear, structured, and reader-friendly.
14. Focus on delivering value, clarity, and actionable insights.
15. The final output must reflect high editorial and ethical standards.
    """