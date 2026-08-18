import sqlite3
import os
from models.customer import Customer
from config import DB_PATH

class CustomerService:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def get_all_customers(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT customer_id, customer_name, phone, email, city, customer_type FROM customer")
        rows = cursor.fetchall()
        conn.close()
        return [Customer(*row) for row in rows]
    
    def get_customer(self, customer_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT customer_id, customer_name, phone, email, city, customer_type FROM customer WHERE customer_id = ?", (customer_id,))
        row = cursor.fetchone()
        conn.close()
        return Customer(*row) if row else None
    
    def add_customer(self, customer):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO customer (customer_id, customer_name, phone, email, city, customer_type)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (customer.customer_id, customer.customer_name, customer.phone, customer.email, customer.city, customer.customer_type))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def update_customer(self, customer):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE customer
                SET customer_name=?, phone=?, email=?, city=?, customer_type=?
                WHERE customer_id=?
            ''', (customer.customer_name, customer.phone, customer.email, customer.city, customer.customer_type, customer.customer_id))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_customer(self, customer_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM customer WHERE customer_id = ?", (customer_id,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False
        finally:
            conn.close()