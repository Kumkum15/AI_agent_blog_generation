from app.services.trends_service import get_trending_topics
from app.services.blog_service import generate_blog, revise_blog
from app.services.publish_service import publish_blog
from .state import BlogState

def fetch_trends(state: BlogState):
    topics = get_trending_topics()
    return {"trending_topics": topics}

def generate_blog_node(state: BlogState):
    # GUARD: If no topic is in state, don't try to generate
    topic = state.get("selected_topic")
    if not topic:
        return state 

    blog = generate_blog(topic)
    return {"blog_draft": blog}

def revise_blog_node(state: BlogState):
    # GUARD: If there's no draft or no feedback, skip revision
    draft = state.get("blog_draft")
    feedback = state.get("feedback")
    
    if not draft or not feedback:
        return state

    revised = revise_blog(draft, feedback)
    return {"final_blog": revised}

def publish_blog_node(state: BlogState):
    # GUARD: Ensure there is a final blog to publish
    final_content = state.get("final_blog") or state.get("blog_draft")
    
    if not final_content:
        return {"publish_status": "No content found to publish."}

    status = publish_blog(final_content)
    return {"publish_status": status}