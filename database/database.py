import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
from contextlib import closing

# Database faylining aniq manzili
DB_NAME = Path(__file__).resolve().parent / "akfa.db"

# Database bilan ulanish
def get_connection():
    return sqlite3.connect(DB_NAME)

# Database'da prices jadvalini yaratish
def create_table():
    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS prices (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_name TEXT NOT NULL,
                    price REAL NOT NULL,
                    change REAL,
                    change_percent TEXT,
                    price_direction TEXT,
                    market_status TEXT,
                    updated_at TEXT,
                    fetched_at TEXT NOT NULL
                )
            """)

# Scraper'dan olingan mahsulot narxlarini database'ga saqlash
def add_price(data):
    # Narxlarni sonli formatga o'tkazish
    price = float(data["price"].replace(",", ""))
    change = float(
        data["change"].replace(",", "").replace("−", "-")
    )

    # Database'ga ma'lumotlarni yozish
    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                INSERT INTO prices (
                    product_name,
                    price,
                    change,
                    change_percent,
                    price_direction,
                    market_status,
                    updated_at,
                    fetched_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                data["product_name"],
                price,
                change,
                data["change_percent"],
                data["price_direction"],
                data["market_status"],
                data["updated_at"],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

# Database'dan barcha narx ma'lumotlarini olish
def get_prices():
    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            SELECT *
            FROM prices
            ORDER BY fetched_at DESC
        """)

        return cursor.fetchall()

# 7 kundan eski narx ma'lumotlarini o'chirish
def delete_old_prices():
    # 7 kun oldingi vaqtni aniqlash
    seven_days_ago = (
        datetime.now() - timedelta(days=7)
    ).strftime("%Y-%m-%d %H:%M:%S")

    # 7 kundan eski yozuvlarni o'chirish
    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                DELETE FROM prices
                WHERE fetched_at < ?
            """, (seven_days_ago,))

if __name__ == "__main__":
    create_table()