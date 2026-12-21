
def find_order_by_id(orders, order_id) -> dict | None:
    return next((order for order in orders if order["id"] == order_id), None)
def get_order_amount(orders, order_id):
    order = find_order_by_id(orders, order_id)
    if order is None:
        return {"success": False, "message": "Order not found", "amount": None}
    return {"success": True, "message": "Order found", "amount": order["amount"]}
