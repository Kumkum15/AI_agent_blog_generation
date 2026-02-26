from langgraph.graph import StateGraph
from .state import BlogState
from .nodes import (
    fetch_trends,
    generate_blog_node,
    revise_blog_node,
    publish_blog_node
)

builder = StateGraph(BlogState)

builder.add_node("fetch_trends", fetch_trends)
builder.add_node("generate_blog", generate_blog_node)
builder.add_node("revise_blog", revise_blog_node)
builder.add_node("publish_blog", publish_blog_node)

builder.set_entry_point("fetch_trends")

builder.add_edge("fetch_trends", "generate_blog")
builder.add_edge("generate_blog", "revise_blog")
builder.add_edge("revise_blog", "publish_blog")

graph = builder.compile()