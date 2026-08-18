import sqlite3
import os
from models.supplier import Supplier
from config import DB_PATH

class SupplierService:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def get_all_suppliers(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT supplier_id, supplier_name, phone, city FROM suppliers")
        rows = cursor.fetchall()
        conn.close()
        return [Supplier(*row) for row in rows]
    
    def get_supplier(self, supplier_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT supplier_id, supplier_name, phone, city FROM suppliers WHERE supplier_id = ?", (supplier_id,))
        row = cursor.fetchone()
        conn.close()
        return Supplier(*row) if row else None
    
    def add_supplier(self, supplier):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO suppliers (supplier_id, supplier_name, phone, city)
                VALUES (?, ?, ?, ?)
            ''', (supplier.supplier_id, supplier.supplier_name, supplier.phone, supplier.city))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def update_supplier(self, supplier):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE suppliers
                SET supplier_name=?, phone=?, city=?
                WHERE supplier_id=?
            ''', (supplier.supplier_name, supplier.phone, supplier.city, supplier.supplier_id))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_supplier(self, supplier_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM suppliers WHERE supplier_id = ?", (supplier_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()