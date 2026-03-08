import sqlite3

def create_db():
    conn = sqlite3.connect("deals.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS deals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shipper_price INTEGER,
        carrier_price INTEGER,
        final_price INTEGER,
        negotiation_time REAL,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

create_db()