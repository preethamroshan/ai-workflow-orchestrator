from nodes.order_tool_selector import select_order_tool


test_cases = [
    "Where is my order? order id is 123",
    "Show my order details, my order id is 456",
    "Cancel my order, id is 456"
]

for message in test_cases:

    print("\n" + "=" * 50)
    print(f"USER: {message}")

    result = select_order_tool({
        "user_message": message
    })

    print("RESULT:")
    print(result)