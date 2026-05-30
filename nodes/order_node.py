from services.logger import log_node_execution
from tools.order_tools import TOOL_REGISTRY

def order_status_handler(state):
    log_node_execution("ORDER_STATUS", state)

    order_id = state.get("order_id")

    history = state.get("conversation_history", [])

    if not order_id:
        history.append("Missing order ID")

        return {
            "response": "Order ID is required.",
            "conversation_history": history,
            "needs_clarification": True
        }

    selected_tool = state["selected_tool"]

    tool_fn = TOOL_REGISTRY[selected_tool]

    result = tool_fn(order_id)

    if not result:
        response = "Order not found."

        history.append(f"Order lookup failed: {order_id}")

        return {
            "response": response,
            "conversation_history": history,
            "needs_clarification": False
        }
    
    if selected_tool == "lookup_order":

        response = (
            f"Your order status is {result['status']} "
            f"and expected delivery is {result['delivery_date']}."
        )

        history.append(f"Order lookup success: {order_id}")

    elif selected_tool == "get_shipping_status":

        response = f"Shipping status: {result}"

        history.append(f"Shipping status lookup: {order_id}")

    elif selected_tool == "cancel_order":

        response = result["message"]

        history.append(f"Order cancelled: {order_id}")

    return {
        "response": response,
        "conversation_history": history,
        "needs_clarification": False
    }