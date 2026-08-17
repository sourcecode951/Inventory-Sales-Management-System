import sqlite3
import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from models.product import Product
from config import DB_PATH   # ✅ Import from config

def view_all_products():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)   # ✅ Use DB_PATH
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        print("\n--- Current Inventory ---")
        if not rows:
            print("No products in the database.")
        else:
            for row in rows:
                product = Product(*row)
                print(f"ID: {product.product_id} | Name: {product.product_name} | Stock: {product.current_stock} | Price: ₹{product.selling_price}")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    view_all_products()