from graphs.support_workflow import graph


session_state = {
    "conversation_history": [],
    "order_id": "",
    "retry_count": 0
}


while True:
    user_input = input("\nUser: ")

    if user_input.lower() == "exit":
        break

    session_state["user_message"] = user_input

    result = graph.invoke(session_state)

    print(f"\nAI: {result['response']}")

    # Persist updated workflow state
    session_state.update(result)