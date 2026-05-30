from services.logger import log_node_execution

def fallback_handler(state):
    log_node_execution("FALLBACK", state)

    history = state.get("conversation_history", [])

    history.append("Fallback triggered")

    return {
        "response": (
            "I'm sorry, I couldn't understand your request. "
            "Please rephrase your question."
        ),
        "conversation_history": history
    }