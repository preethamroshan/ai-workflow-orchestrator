from services.logger import log_node_execution

def confirmation_handler(state):
    log_node_execution("CONFIRMATION", state)

    history = state.get("conversation_history", [])

    history.append("Confirmation step completed")

    previous_response = state["response"]

    final_response = (
        f"{previous_response}\n\n"
        "Is there anything else I can help you with today?"
    )

    return {
        "response": final_response,
        "conversation_history": history
    }