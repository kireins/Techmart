def update_shipping_status(order_id, status):
    print(f"Order {order_id} shipping status updated to: {status}")
    return {"order_id": order_id, "status": status}
