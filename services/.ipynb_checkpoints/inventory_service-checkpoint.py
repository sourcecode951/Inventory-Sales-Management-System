import sqlite3
import os
from config import DB_PATH

class InventoryService:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def get_low_stock_products(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT product_id, product_name, current_stock, minimum_stock FROM products WHERE current_stock < minimum_stock AND current_stock > 0')
        results = cursor.fetchall()
        conn.close()
        return results
    
    def get_out_of_stock_products(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT product_id, product_name, current_stock FROM products WHERE current_stock = 0')
        results = cursor.fetchall()
        conn.close()
        return results
    
    def calculate_inventory_value(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT SUM(current_stock * cost_price) FROM products')
        result = cursor.fetchone()[0]
        conn.close()
        return result or 0.0