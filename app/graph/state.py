from typing import TypedDict, List


class BlogState(TypedDict, total=False):
    trending_topics: List[str]
    selected_topic: str
    blog_draft: str
    feedback: str
    final_blog: str
    publish_status: str