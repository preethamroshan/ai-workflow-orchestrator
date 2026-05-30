import re

from services.logger import log_node_execution


def extract_entities(state):
    log_node_execution("ENTITY_EXTRACTOR", state)

    user_message = state["user_message"]

    order_id_match = re.search(r"\b\d{3}\b", user_message)

    if order_id_match:
        return {
            "order_id": order_id_match.group()
        }

    return {}