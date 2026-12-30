
from psycopg2.extras import RealDictCursor

from app.database.database import get_connection

def update_user_role(user_id, role_id):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """UPDATE users
                        SET role_id = %s
                        WHERE user_id = %s
                        RETURNING user_id, role_id, first_name, last_name,
                            email, date_of_birth, created_at;
                    """,
                    (role_id, user_id)
                )
                user = cursor.fetchone()
        return user
    finally:
        conn.close()