import sqlite3
import os
import random
from datetime import datetime, timedelta

def generate_test_data():
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'inventory.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Generating test data...")
    
    # Generate 10 test products
    for i in range(1, 11):
        cursor.execute('''
            INSERT OR IGNORE INTO products 
            (product_id, product_name, category, brand, supplier, cost_price, selling_price, opening_stock, current_stock, minimum_stock, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"T{i:03d}", f"Test Product {i}", "Test Category", "Test Brand", "Test Supplier",
            random.uniform(10, 100), random.uniform(20, 200), 50, 50, 10, "Active"
        ))
    
    conn.commit()
    conn.close()
    print("Test data generated!")

if __name__ == "__main__":
    generate_test_data()