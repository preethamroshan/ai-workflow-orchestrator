from services.llm import llm
from services.logger import log_node_execution

def faq_handler(state):
    log_node_execution("FAQ", state)

    user_message = state["user_message"]

    prompt = f"""
    You are a helpful customer support assistant.

    Answer the customer's FAQ professionally.
    Respond professionally and briefly.

    Keep the response under 3 sentences.

    Customer message:
    {user_message}
    """

    response = llm.invoke(prompt)

    history = state.get("conversation_history", [])

    history.append(f"FAQ handled: {user_message}")

    return {
        "response": response.content,
        "conversation_history": history
    }