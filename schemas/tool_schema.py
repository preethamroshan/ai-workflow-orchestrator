from typing import Literal
from pydantic import BaseModel


class ToolOutput(BaseModel):
    tool: Literal[
        "lookup_order",
        "get_shipping_status",
        "cancel_order"
    ]