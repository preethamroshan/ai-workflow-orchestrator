from datetime import datetime
import json


def log_node_execution(node_name, state):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 60)
    print(f"[{timestamp}] NODE: {node_name}")
    print("=" * 60)

    print(json.dumps(state, indent=2))