import json

from services.llm import llm
from services.logger import log_node_execution
from schemas.tool_schema import ToolOutput


def select_order_tool(state):

    log_node_execution("ORDER_TOOL_SELECTOR", state)

    user_message = state["user_message"]

    prompt = f"""
    Choose the correct tool.

    Available tools:

    - lookup_order
      Use when user wants order details.

    - get_shipping_status
      Use when user asks where their order is.

    - cancel_order
      Use when user wants to cancel an order.

    User:
    {user_message}

    Return JSON only:

    {{
        "tool": "lookup_order | get_shipping_status | cancel_order"
    }}
    """

    response = llm.invoke(prompt)

    try:

        data = json.loads(response.content)

        tool_obj = ToolOutput(**data)

        tool = tool_obj.tool

    except Exception:

        tool = "lookup_order"

    return {
        "selected_tool": tool
    }