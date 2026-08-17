import os
import sqlite3

def reset():
    confirm = input("⚠️ WARNING: This will delete ALL data! Are you sure? (yes/no): ")
    if confirm.lower() != 'yes':
        print("Reset cancelled.")
        return
    
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'inventory.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Drop all tables
    cursor.execute("DROP TABLE IF EXISTS sale_items")
    cursor.execute("DROP TABLE IF EXISTS sales")
    cursor.execute("DROP TABLE IF EXISTS purchase_items")
    cursor.execute("DROP TABLE IF EXISTS purchases")
    cursor.execute("DROP TABLE IF EXISTS products")
    cursor.execute("DROP TABLE IF EXISTS customer")
    cursor.execute("DROP TABLE IF EXISTS suppliers")
    
    conn.commit()
    conn.close()
    print("Database reset completed! Run init_db.py to recreate tables.")

if __name__ == "__main__":
    reset()