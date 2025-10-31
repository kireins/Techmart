from database import get_db_connection

def get_all_products():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    db.close()
    return products

def add_product(name, category, price, stock):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)",
        (name, category, price, stock)
    )
    db.commit()
    db.close()
