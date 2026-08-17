import sqlite3
import os
from models.sale import Sale
from models.sale_items import SaleItem
from config import DB_PATH

class SalesService:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def record_sale(self, sale, items):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            for item in items:
                cursor.execute('SELECT current_stock FROM products WHERE product_id = ?', (item.product_id,))
                row = cursor.fetchone()
                if not row:
                    raise ValueError(f"Product {item.product_id} not found")
                if row[0] < item.quantity:
                    raise ValueError(f"Insufficient stock for product {item.product_id}. Available: {row[0]}, Requested: {item.quantity}")
            
            cursor.execute('INSERT INTO sales (sale_id, sale_date, customer_id, total_amount, discount, payment_method) VALUES (?, ?, ?, ?, ?, ?)',
                (sale.sale_id, sale.sale_date, sale.customer_id, sale.total_amount, sale.discount, sale.payment_method))
            
            for item in items:
                cursor.execute('INSERT INTO sale_items (sale_id, product_id, quantity, selling_price, line_total) VALUES (?, ?, ?, ?, ?)',
                    (sale.sale_id, item.product_id, item.quantity, item.selling_price, item.line_total))
                cursor.execute('UPDATE products SET current_stock = current_stock - ? WHERE product_id = ?', (item.quantity, item.product_id))
            
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()