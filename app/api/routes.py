from fastapi import APIRouter
from pydantic import BaseModel
from app.services.trends_service import get_trending_topics
from app.services.blog_service import generate_blog, revise_blog
from app.services.publish_service import publish_blog

router = APIRouter()

current_blog = None


class BroadTopic(BaseModel):
    keyword: str


class FinalTopic(BaseModel):
    topic: str


class Feedback(BaseModel):
    feedback: str


# STEP 1 → Fetch related trending topics
@router.post("/trends")
def fetch_trends(data: BroadTopic):
    return get_trending_topics(data.keyword)


# STEP 2 → Generate blog
@router.post("/generate")
def generate(data: FinalTopic):
    global current_blog
    blog = generate_blog(data.topic)
    current_blog = blog
    return {"blog": blog}


# STEP 3 → Revise
@router.post("/revise")
def revise(data: Feedback):
    global current_blog
    updated = revise_blog(current_blog, data.feedback)
    current_blog = updated
    return {"revised_blog": updated}


# STEP 4 → Publish
@router.post("/publish")
def publish():
    status = publish_blog(current_blog)
    return {"message": status}