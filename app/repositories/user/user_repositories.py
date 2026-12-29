
from psycopg2.extras import RealDictCursor

from app.database.database import get_connection



def get_user_by_email(email: str):
    conn = get_connection()

    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                user = cursor.fetchone()
        return user
    finally:
        conn.close()   



def create_user(first_name, last_name, email, date_of_birth, password_hash):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """INSERT INTO users(first_name, last_name, email, date_of_birth, password_hash)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING user_id, role_id, first_name, last_name, email, date_of_birth, created_at"""
                    ,(
                       first_name, last_name, email, date_of_birth, password_hash
                    )
                )
                user = cursor.fetchone()
        return user
    finally:
        conn.close()



def get_user_by_id(user_id: int):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("SELECT * FROM users where user_id = %s",(user_id,))
                user = cursor.fetchone()
        return user
    finally:
        conn.close()

