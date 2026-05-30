from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver


class State(TypedDict):
    count: int


def increment(state):
    return {
        "count": state["count"] + 1
    }


builder = StateGraph(State)

builder.add_node("increment", increment)

builder.add_edge(START, "increment")
builder.add_edge("increment", END)


with SqliteSaver.from_conn_string("checkpoints.db") as memory:

    graph = builder.compile(
        checkpointer=memory
    )

    config = {
        "configurable": {
            "thread_id": "user_2"
        }
    }

    result = graph.invoke(
        {"count": 0},
        config=config
    )
    snapshot = graph.get_state(config)