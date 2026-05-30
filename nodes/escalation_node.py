from services.logger import log_node_execution

def escalation_handler(state):
    log_node_execution("ESCALATION", state)

    history = state.get("conversation_history", [])

    history.append("Escalated to human support")

    return {
        "response": (
            "I'm transferring you to a human support agent "
            "for further assistance."
        ),
        "conversation_history": history
    }