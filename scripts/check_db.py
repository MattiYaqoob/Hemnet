from app.database.database import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("SELECT current_database(), current_user")
print(cur.fetchone())

cur.execute("SELECT * FROM roles")
print(cur.fetchall())

conn.close()