ORDERS = {
    "123": {
        "status": "Shipped",
        "delivery_date": "Tomorrow"
    },
    "456": {
        "status": "Processing",
        "delivery_date": "In 3 days"
    }
}


def lookup_order(order_id):
    return ORDERS.get(order_id)


def get_shipping_status(order_id):

    shipping_data = {
        "123": "Out For Delivery",
        "456": "In Transit"
    }

    return shipping_data.get(order_id)


def cancel_order(order_id):

    return {
        "success": True,
        "message": f"Order {order_id} cancelled successfully."
    }

TOOL_REGISTRY = {
    "lookup_order": lookup_order,
    "get_shipping_status": get_shipping_status,
    "cancel_order": cancel_order
}