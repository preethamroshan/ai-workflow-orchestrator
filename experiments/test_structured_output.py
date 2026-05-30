import json

from services.llm import llm
from schemas.intent_schema import IntentOutput


prompt = """
Classify the user intent.

Possible intents:
- faq
- refund
- order_status

User: I need my money back

Return JSON only in this format:

{
    "intent": "refund"
}
"""

response = llm.invoke(prompt)

data = json.loads(response.content)

intent_obj = IntentOutput(**data)

print(intent_obj)
print(intent_obj.intent)