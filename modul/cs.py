from database import get_db_connection

def add_feedback(user_id, message):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO feedback (user_id, message) VALUES (%s, %s)",
        (user_id, message)
    )
    db.commit()
    db.close()
