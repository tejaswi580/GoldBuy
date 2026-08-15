import sqlite3
from datetime import datetime

DB_NAME = "goldbuy.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calculations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            purity TEXT,
            gold_rate REAL,
            weight REAL,
            making_charge REAL,
            wastage REAL,
            stone_charge REAL,
            other_charge REAL,
            subtotal REAL,
            gst REAL,
            final_price REAL
        )
    """)

    conn.commit()
    conn.close()


def save_calculation(
    purity,
    gold_rate,
    weight,
    making_charge,
    wastage,
    stone_charge,
    other_charge,
    subtotal,
    gst,
    final_price
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO calculations (
            date,
            purity,
            gold_rate,
            weight,
            making_charge,
            wastage,
            stone_charge,
            other_charge,
            subtotal,
            gst,
            final_price
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        purity,
        gold_rate,
        weight,
        making_charge,
        wastage,
        stone_charge,
        other_charge,
        subtotal,
        gst,
        final_price
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            date,
            purity,
            gold_rate,
            weight,
            making_charge,
            wastage,
            stone_charge,
            other_charge,
            subtotal,
            gst,
            final_price
        FROM calculations
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def clear_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM calculations")

    conn.commit()
    conn.close()


init_db()