import json
from schemas.intent_schema import IntentOutput
from services.llm import llm
from services.logger import log_node_execution

def route_intent(state):

    log_node_execution("ROUTER", state)
    user_message = state["user_message"]

    prompt = f"""
    Classify the user intent.

    Possible intents:
    - faq
    - refund
    - order_status
    - fallback

    Examples:

    User: What are your timings?
    Intent: faq

    User: Where is my order?
    Intent: order_status

    User: I need my money back
    Intent: refund

    User: I want money back
    Intent: refund

    User: I need a refund
    Intent: refund

    User: Give me my money back
    Intent: refund

    User: I want my payment returned
    Intent: refund

    User message:
    {user_message}

    Return JSON only:

    {{
        "intent": "faq | refund | order_status | fallback"
    }}
    """
    if (
        state.get("needs_clarification")
        and state.get("order_id")
    ):
        return {
            "intent": "order_status"
        }
    response = llm.invoke(prompt)

    try:
        data = json.loads(response.content)

        intent_obj = IntentOutput(**data)

        intent = intent_obj.intent

    except Exception:
        intent = "fallback"

    return {
        "intent": intent
    }