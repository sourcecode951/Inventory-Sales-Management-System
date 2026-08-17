import csv
import sqlite3
import os
from datetime import datetime
from config import DB_PATH

class DataImporter:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
        self.errors = []
        self.imported = 0
        self.rejected = 0
    
    def read_csv(self, file_path):
        data = []
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    cleaned_row = {}
                    for key, value in row.items():
                        cleaned_key = key.strip().lower().replace(' ', '_')
                        cleaned_row[cleaned_key] = value.strip()
                    data.append(cleaned_row)
            return data
        except Exception as e:
            self.errors.append(f"Error reading {file_path}: {str(e)}")
            return []
    
    def import_suppliers(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO suppliers (supplier_id, supplier_name, phone, city)
                    VALUES (?, ?, ?, ?)
                ''', (
                    row.get('supplier_id'),
                    row.get('supplier_name'),
                    row.get('phone'),
                    row.get('city')
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_customers(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO customer (customer_id, customer_name, phone, email, city, customer_type)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    row.get('customer_id'),
                    row.get('customer_name'),
                    row.get('phone'),
                    row.get('email'),
                    row.get('city'),
                    row.get('customer_type')
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_products(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO products 
                    (product_id, product_name, category, brand, supplier, 
                     cost_price, selling_price, opening_stock, current_stock, 
                     minimum_stock, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    row.get('id'),
                    row.get('name'),
                    row.get('category'),
                    row.get('brand'),
                    row.get('supplier'),          # ✅ Use 'supplier' column
                    float(row.get('cost_price', 0)),
                    float(row.get('selling_price', 0)),
                    int(row.get('opening_stock', 0)),
                    int(row.get('current_stock', 0)),
                    int(row.get('minimum_stock', 0)),
                    row.get('status', 'Active')
                ))
                self.imported += 1
            except sqlite3.Error as e:
                self.errors.append(f"Product {row.get('id')}: {str(e)}")
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_purchases(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO purchases (purchase_id, purchase_date, supplier_id, total_amount)
                    VALUES (?, ?, ?, ?)
                ''', (
                    row.get('purchase_id'),
                    row.get('purchase_date'),
                    row.get('supplier_id'),
                    float(row.get('total_amount', 0))
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_purchase_items(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO purchase_items 
                    (purchase_id, product_id, quantity, cost_price, line_total)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    row.get('purchase_id'),
                    row.get('product_id'),
                    int(row.get('quantity', 0)),
                    float(row.get('cost_price', 0)),
                    float(row.get('line_total', 0))
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_sales(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO sales 
                    (sale_id, sale_date, customer_id, total_amount, discount, payment_method)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    row.get('sale_id'),
                    row.get('sale_date'),
                    row.get('customer_id'),
                    float(row.get('total_amount', 0)),
                    float(row.get('discount', 0)),
                    row.get('payment_method')
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_sale_items(self, file_path):
        self.imported = 0
        self.rejected = 0
        data = self.read_csv(file_path)
        if not data:
            return 0, 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for row in data:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO sale_items 
                    (sale_id, product_id, quantity, selling_price, line_total)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    row.get('sale_id'),
                    row.get('product_id'),
                    int(row.get('quantity', 0)),
                    float(row.get('selling_price', 0)),
                    float(row.get('line_total', 0))
                ))
                self.imported += 1
            except sqlite3.Error:
                self.rejected += 1
        conn.commit()
        conn.close()
        return self.imported, self.rejected

    def import_all(self, data_dir=None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        results = {}
        
        # Correct import order: parents first, children last
        files = [
            ('suppliers.csv', self.import_suppliers),
            ('customer.csv', self.import_customers),
            ('product.csv', self.import_products),
            ('purchases.csv', self.import_purchases),
            ('purchase_items.csv', self.import_purchase_items),
            ('sales.csv', self.import_sales),
            ('sale_items.csv', self.import_sale_items)
        ]
        
        for filename, import_func in files:
            file_path = os.path.join(data_dir, filename)
            if os.path.exists(file_path):
                print(f"Importing {filename}...")
                imported, rejected = import_func(file_path)
                results[filename] = (imported, rejected)
            else:
                print(f"❌ File not found: {filename}")
        
        return results

    def print_summary(self, results):
        print("\n" + "="*60)
        print("DATA IMPORT SUMMARY")
        print("="*60)
        print(f"{'File':<30} {'Imported':>10} {'Rejected':>10}")
        print("-"*60)
        total_i, total_r = 0, 0
        for filename, (imported, rejected) in results.items():
            print(f"{filename:<30} {imported:>10} {rejected:>10}")
            total_i += imported
            total_r += rejected
        print("-"*60)
        print(f"{'TOTAL':<30} {total_i:>10} {total_r:>10}")
        print("="*60)