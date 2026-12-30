
from langgraph.graph import StateGraph, START, END

from langgraph.checkpoint.mongodb import MongoDBSaver

from app.agents.state import ResolveAIState

from app.agents.classification_node import classification_node

from app.agents.response_node import response_node

from app.agents.human_review_node import human_review_node

from app.agents.routing import route_after_classification

from app.database.mongo import client, MONGODB_DATABASE


# STEP 1: Create the StateGraph
graph = StateGraph(ResolveAIState)


# STEP 2: Register nodes
graph.add_node("classification", classification_node)

graph.add_node("response", response_node)

graph.add_node("human_review", human_review_node)


# STEP 3: Define starting point
graph.add_edge(START, "classification")


# STEP 4: Define conditional routing
graph.add_conditional_edges(

    "classification",

    route_after_classification,

    {
        "escalate": "human_review",
        "resolve": "response"
    }

)


# STEP 5: Define ending points
graph.add_edge("response", END)

graph.add_edge("human_review", END)


# STEP 6: Initialize MongoDB checkpointer
checkpointer = MongoDBSaver(

    client,

    db_name=MONGODB_DATABASE,

    checkpoint_collection_name="langgraph_checkpoints",

    writes_collection_name="langgraph_checkpoint_writes"

)


# STEP 7: Compile graph with persistent checkpointing
resolveai_graph = graph.compile(

    checkpointer=checkpointer

)
