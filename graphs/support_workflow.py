from langgraph.graph import StateGraph, END

from state.workflow_state import WorkflowState

from nodes.router import route_intent
from nodes.faq_node import faq_handler
from nodes.refund_node import refund_handler
from nodes.order_node import order_status_handler
from nodes.fallback_node import fallback_handler
from nodes.confirmation_node import confirmation_handler
from nodes.clarification_node import clarification_handler
from nodes.escalation_node import escalation_handler
from nodes.entity_extractor import extract_entities
from nodes.order_tool_selector import select_order_tool

workflow = StateGraph(WorkflowState)

# Add nodes
workflow.add_node("router", route_intent)
workflow.add_node("faq", faq_handler)
workflow.add_node("refund", refund_handler)
workflow.add_node("order_status", order_status_handler)
workflow.add_node("fallback", fallback_handler)
workflow.add_node("confirmation", confirmation_handler)
workflow.add_node("clarification", clarification_handler)
workflow.add_node("escalation", escalation_handler)
workflow.add_node("entity_extractor", extract_entities)
workflow.add_node("order_tool_selector", select_order_tool)

# Entry point
workflow.set_entry_point("entity_extractor")


# Conditional routing
def route_decision(state):
    return state["intent"]

def order_next_step(state):
    if state.get("needs_clarification"):
        return "clarification"

    return "confirmation"

def clarification_next_step(state):
    retry_count = state.get("retry_count", 0)

    if retry_count >= 2:
        return "escalation"

    return "end"

workflow.add_edge("entity_extractor", "router")
workflow.add_conditional_edges(
    "router",
    route_decision,
    {
        "faq": "faq",
        "refund": "refund",
        "order_status": "order_tool_selector",
        "fallback": "fallback"
    }
)
workflow.add_edge(
    "order_tool_selector",
    "order_status"
)
workflow.add_conditional_edges(
    "order_status",
    order_next_step,
    {
        "clarification": "clarification",
        "confirmation": "confirmation"
    }
)
workflow.add_conditional_edges(
    "clarification",
    clarification_next_step,
    {
        "escalation": "escalation",
        "end": END
    }
)

# End edges
workflow.add_edge("faq", END)
workflow.add_edge("refund", "confirmation")
workflow.add_edge("fallback", END)
workflow.add_edge("confirmation", END)
workflow.add_edge("escalation", END)

graph = workflow.compile()