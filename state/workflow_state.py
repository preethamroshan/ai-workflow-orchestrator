from typing import TypedDict, List, Optional


class WorkflowState(TypedDict):
    user_message: str
    intent: str
    response: str
    conversation_history: List[str]
    order_id: Optional[str]
    needs_clarification: bool
    retry_count: int
    selected_tool: str