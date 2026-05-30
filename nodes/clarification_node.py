from services.logger import log_node_execution

def clarification_handler(state):

    log_node_execution("CLARIFICATION", state)

    history = state.get("conversation_history", [])

    retry_count = state.get("retry_count", 0)

    retry_count += 1

    history.append(
        f"Clarification requested attempt {retry_count}"
    )

    return {
        "response": (
            "Could you please provide your order ID "
            "so I can check your order status?"
        ),
        "conversation_history": history,
        "retry_count": retry_count
    }