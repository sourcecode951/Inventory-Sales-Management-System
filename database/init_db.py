import sqlite3
import os

def initialize_database():
    # Get the directory where this script is located
    db_dir = os.path.dirname(__file__)
    db_path = os.path.join(db_dir, 'inventory.db')
    
    # Connect to SQLite database (creates the file if it doesn't exist)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create suppliers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS suppliers (
            supplier_id TEXT PRIMARY KEY,
            supplier_name TEXT NOT NULL,
            phone TEXT,
            city TEXT
        )
    ''')

    # Create customer table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customer (
            customer_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            city TEXT,
            customer_type TEXT
        )
    ''')

    # Create products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT,
            brand TEXT,
            supplier TEXT,
            cost_price REAL,
            selling_price REAL,
            opening_stock INTEGER,
            current_stock INTEGER,
            minimum_stock INTEGER,
            status TEXT
        )
    ''')
    
    # Create purchases table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchases (
            purchase_id TEXT PRIMARY KEY,
            purchase_date TEXT,
            supplier_id TEXT,
            total_amount REAL,
            FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
        )
    ''')

    # Create purchase_items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            purchase_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            cost_price REAL,
            line_total REAL,
            FOREIGN KEY (purchase_id) REFERENCES purchases(purchase_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')

    # Create sales table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            sale_id TEXT PRIMARY KEY,
            sale_date TEXT,
            customer_id TEXT,
            total_amount REAL,
            discount REAL,
            payment_method TEXT,
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
        )
    ''')

    # Create sale_items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sale_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            selling_price REAL,
            line_total REAL,
            FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Database and all tables created successfully!")
    print(f"📁 Database location: {db_path}")

if __name__ == "__main__":
    initialize_database()