import sqlite3
import os

DATABASE_PATH = 'purchase_slips.db'

def init_db():
    """Initialize the database and create tables if they don't exist"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_slips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            bill_no INTEGER NOT NULL,
            supplier_name TEXT,
            address TEXT,
            vehicle_no TEXT,
            driver_name TEXT,
            material_desc TEXT,
            quantity REAL,
            rate REAL,
            subtotal REAL,
            freight_charges REAL DEFAULT 0,
            loading_unloading REAL DEFAULT 0,
            weight_shortage REAL DEFAULT 0,
            moisture_deduction REAL DEFAULT 0,
            other_deductions REAL DEFAULT 0,
            total_deductions REAL,
            net_total REAL,
            prepared_by TEXT,
            remarks TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

def get_db_connection():
    """Get a database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_next_bill_no():
    """Get the next bill number"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT MAX(bill_no) as max_bill FROM purchase_slips')
    result = cursor.fetchone()
    conn.close()

    if result['max_bill'] is None:
        return 1
    return result['max_bill'] + 1
