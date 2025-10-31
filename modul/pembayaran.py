def process_payment(order_id, amount):
    print(f"Processing payment for Order {order_id}, amount: {amount}")
    return {"status": "success", "order_id": order_id, "amount": amount}
