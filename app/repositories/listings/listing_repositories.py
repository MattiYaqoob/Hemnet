from psycopg2.extras import RealDictCursor

from app.database.database import get_connection


def get_active_listings():
    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """SELECT l.listing_id, l.title, l.asking_price, l.status,
                              p.street_address, p.city, p.rooms, p.boarea,
                              p.monthly_fee
                    FROM listings l
                    JOIN properties p ON p.property_id = l.property_id
                    WHERE l.status = 'ACTIVE'
                    ORDER BY l.published_at DESC"""
                )
                return cursor.fetchall()
    finally:
        conn.close()