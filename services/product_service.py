import sqlite3
import os
from models.product import Product

class ProductService:
    def __init__(self, db_path=None):
        if db_path is None:
            self.db_path = os.path.join(os.getcwd(), 'database', 'inventory.db')
        else:
            self.db_path = db_path
    
    def add_product(self, product):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO products 
                (product_id, product_name, category, brand, supplier, 
                 cost_price, selling_price, opening_stock, current_stock, 
                 minimum_stock, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                product.product_id, product.product_name, product.category, product.brand, product.supplier,
                product.cost_price, product.selling_price, product.opening_stock,
                product.current_stock, product.minimum_stock, product.status
            ))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def get_all_products(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()
        conn.close()
        return [Product(*row) for row in rows]
    
    def get_product(self, product_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE product_id = ?", (product_id,))
        row = cursor.fetchone()
        conn.close()
        return Product(*row) if row else None
    
    def update_product(self, product):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE products 
                SET product_name=?, category=?, brand=?, supplier=?, 
                    cost_price=?, selling_price=?, opening_stock=?, 
                    current_stock=?, minimum_stock=?, status=?
                WHERE product_id=?
            ''', (
                product.product_name, product.category, product.brand, product.supplier,
                product.cost_price, product.selling_price, product.opening_stock,
                product.current_stock, product.minimum_stock, product.status,
                product.product_id
            ))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_product(self, product_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM products WHERE product_id = ?", (product_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()