import sqlite3

DB_NAME = "donasi.db"

def create_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn

def initialize_db():
    conn = create_connection()
    cursor = conn.cursor()

    # Tabel donatur
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donatur (
        id_donatur INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT NOT NULL,
        email TEXT
    )
    """)

    # Tabel donasi
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donasi (
        id_donasi INTEGER PRIMARY KEY AUTOINCREMENT,
        id_donatur INTEGER,
        jumlah REAL NOT NULL,
        tanggal TEXT NOT NULL,
        FOREIGN KEY(id_donatur) REFERENCES donatur(id_donatur)
    )
    """)

    conn.commit()
    conn.close()
