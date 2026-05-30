from typing import Literal
from pydantic import BaseModel


class IntentOutput(BaseModel):
    intent: Literal[
        "faq",
        "refund",
        "order_status",
        "fallback"
    ]