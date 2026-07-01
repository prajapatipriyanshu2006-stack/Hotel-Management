import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS bookings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100),
            email VARCHAR(100),
            room_type VARCHAR(50),
            check_in DATE,
            check_out DATE,
            status VARCHAR(50) DEFAULT 'Pending'
        )
    ''')
    # Try to add the column if the table already exists
    try:
        conn.execute('ALTER TABLE bookings ADD COLUMN status VARCHAR(50) DEFAULT "Pending"')
    except sqlite3.OperationalError:
        pass # Column already exists
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")
