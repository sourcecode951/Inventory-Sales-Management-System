import sqlite3
import os
from models.purchase import Purchase
from models.purchase_items import PurchaseItem
from config import DB_PATH

class PurchaseService:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def record_purchase(self, purchase, items):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO purchases (purchase_id, purchase_date, supplier_id, total_amount)
                VALUES (?, ?, ?, ?)
            ''', (purchase.purchase_id, purchase.purchase_date, purchase.supplier_id, purchase.total_amount))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO purchase_items (purchase_id, product_id, quantity, cost_price, line_total)
                    VALUES (?, ?, ?, ?, ?)
                ''', (purchase.purchase_id, item.product_id, item.quantity, item.cost_price, item.line_total))
                
                # Increase stock
                cursor.execute('''
                    UPDATE products 
                    SET current_stock = current_stock + ?
                    WHERE product_id = ?
                ''', (item.quantity, item.product_id))
            
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def get_all_purchase_items(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT pi.id, pi.purchase_id, p.product_name, pi.quantity, pi.cost_price, pi.line_total
            FROM purchase_items pi
            JOIN products p ON pi.product_id = p.product_id
            ORDER BY pi.purchase_id, pi.id
        ''')
        rows = cursor.fetchall()
        conn.close()
        return rows