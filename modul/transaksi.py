from database import get_db_connection

def create_order(user_id, product_id, quantity, total_price):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO orders (user_id, product_id, quantity, total_price) VALUES (%s, %s, %s, %s)",
        (user_id, product_id, quantity, total_price)
    )
    db.commit()
    db.close()
