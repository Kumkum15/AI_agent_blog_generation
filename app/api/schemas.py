from pydantic import BaseModel


class TopicSelection(BaseModel):
    topic: str


class FeedbackInput(BaseModel):
    feedback: str