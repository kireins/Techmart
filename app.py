from flask import Flask, jsonify, request
from modul import produk, user, transaksi, pembayaran, pengiriman

app = Flask(__name__)

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(produk.get_all_products())

@app.route("/register", methods=["POST"])
def register_user():
    data = request.get_json()
    user.register_user(data["username"], data["email"], data["password"])
    return jsonify({"message": "User registered successfully"})

@app.route("/order", methods=["POST"])
def create_order():
    data = request.get_json()
    transaksi.create_order(data["user_id"], data["product_id"], data["quantity"], data["total_price"])
    pembayaran.process_payment(1, data["total_price"])
    pengiriman.update_shipping_status(1, "Processed")
    return jsonify({"message": "Order processed successfully"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
