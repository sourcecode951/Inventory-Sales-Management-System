import sys
import os
from database.init_db import initialize_database
from view_inventory import view_all_products
from services.product_service import ProductService
from services.sales_service import SalesService
from services.inventory_service import InventoryService
from reports.daily_report import DailyReport
from reports.weekly_report import WeeklyReport
from reports.monthly_report import MonthlyReport
from reports.excel_report import ExcelExporter
from models.product import Product
from models.sale import Sale
from models.sale_items import SaleItem
from models.customer import Customer
from models.supplier import Supplier
from models.purchase import Purchase
from models.purchase_items import PurchaseItem
from services.purchase_service import PurchaseService
from services.customer_service import CustomerService
from services.supplier_service import SupplierService

def show_menu():
    print("\n" + "="*50)
    print("     ABC SUPER STORE - INVENTORY SYSTEM")
    print("="*50)
    print("1. Initialize Database")
    print("2. Import Data from CSV")
    print("3. View All Products")
    print("4. Add New Product")
    print("5. Record Sale")
    print("6. Record Purchase")
    print("7. View Reports")
    print("8. Check Stock Status")
    print("9. Export Report to Excel")
    print("10. Monthly Comparison")
    print("11. View Purchase Items")
    print("12. View Customers")
    print("13. Add Customer")
    print("14. Update Customer")
    print("15. Delete Customer")
    print("16. View Suppliers")
    print("17. Add Supplier")
    print("18. Update Supplier")
    print("19. Delete Supplier")
    print("20. Update Product")
    print("21. Delete Product")
    print("22. Exit")
    print("="*50)

def import_data():
    print("\n--- Data Import ---")
    from services.data_import import DataImporter
    importer = DataImporter()
    results = importer.import_all()
    importer.print_summary(results)

def record_sale():
    print("\n--- Record Sale ---")
    sale_id = input("Sale ID (e.g., S011): ").strip()
    sale_date = input("Date (YYYY-MM-DD): ").strip()
    customer_id = input("Customer ID: ").strip()
    payment_method = input("Payment Method (Cash/Card/UPI): ").strip()
    
    items = []
    while True:
        product_id = input("Product ID (or 'done' to finish): ").strip()
        if product_id.lower() == 'done':
            break
        quantity = int(input("Quantity: "))
        selling_price = float(input("Selling Price: "))
        line_total = quantity * selling_price
        items.append(SaleItem(None, sale_id, product_id, quantity, selling_price, line_total))
    
    total_amount = sum(item.line_total for item in items)
    discount = float(input("Discount amount: ").strip() or "0")
    net_amount = total_amount - discount
    
    sale = Sale(sale_id, sale_date, customer_id, net_amount, discount, payment_method)
    
    service = SalesService()
    try:
        service.record_sale(sale, items)
        print(f"\n✅ Sale {sale_id} recorded successfully!")
        print(f"Total: ₹{net_amount:,.2f}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def record_purchase():
    print("\n--- Record Purchase ---")
    purchase_id = input("Purchase ID (e.g., P009): ").strip()
    purchase_date = input("Date (YYYY-MM-DD): ").strip()
    supplier_id = input("Supplier ID: ").strip()
    
    items = []
    while True:
        product_id = input("Product ID (or 'done' to finish): ").strip()
        if product_id.lower() == 'done':
            break
        quantity = int(input("Quantity: "))
        cost_price = float(input("Cost Price: "))
        line_total = quantity * cost_price
        items.append(PurchaseItem(None, purchase_id, product_id, quantity, cost_price, line_total))
    
    total_amount = sum(item.line_total for item in items)
    
    purchase = Purchase(purchase_id, purchase_date, supplier_id, total_amount)
    
    service = PurchaseService()
    try:
        service.record_purchase(purchase, items)
        print(f"\n✅ Purchase {purchase_id} recorded successfully!")
        print(f"Total: ₹{total_amount:,.2f}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def view_reports():
    print("\n--- Reports ---")
    print("1. Daily Report")
    print("2. Weekly Report")
    print("3. Monthly Report")
    print("4. Back to Main Menu")
    
    choice = input("Enter choice: ").strip()
    
    if choice == '1':
        date = input("Enter date (YYYY-MM-DD): ").strip()
        report = DailyReport()
        data = report.generate(date)
        report.print_report(data)
    
    elif choice == '2':
        report = WeeklyReport()
        data = report.generate()
        report.print_report(data)
    
    elif choice == '3':
        year = int(input("Enter year (e.g., 2026): "))
        month = int(input("Enter month (1-12): "))
        report = MonthlyReport()
        data = report.get_monthly_data(year, month)
        print(f"\n{'='*50}")
        print(f"MONTHLY REPORT - {month}/{year}")
        print('='*50)
        print(f"Orders:     {data['orders']}")
        print(f"Units:      {data['units']}")
        print(f"Revenue:    ₹{data['revenue']:,.2f}")
        print(f"Profit:     ₹{data['profit']:,.2f}")
        print(f"Profit %:   {data['profit_percentage']:.2f}%")
        print(f"Avg Order:  ₹{data['avg_order']:,.2f}")
        print(f"Top Product: {data['top_product']}")
        print('='*50)

def check_stock_status():
    print("\n--- Stock Status ---")
    service = InventoryService()
    
    low_stock = service.get_low_stock_products()
    if low_stock:
        print("\n⚠️ LOW STOCK PRODUCTS")
        print(f"{'ID':<6} {'Product Name':<40} {'Stock':<10} {'Min':<10}")
        print("-" * 70)
        for product in low_stock:
            print(f"{product[0]:<6} {product[1][:38]:<40} {product[2]:<10} {product[3]:<10}")
    else:
        print("\n✅ No low stock products")
    
    out_of_stock = service.get_out_of_stock_products()
    if out_of_stock:
        print("\n🚫 OUT OF STOCK PRODUCTS")
        print(f"{'ID':<6} {'Product Name':<40}")
        print("-" * 50)
        for product in out_of_stock:
            print(f"{product[0]:<6} {product[1][:38]:<40}")
    else:
        print("\n✅ No out of stock products")
    
    value = service.calculate_inventory_value()
    print(f"\n💰 Total Inventory Value: ₹{value:,.2f}")

def export_to_excel():
    print("\n--- Export to Excel ---")
    print("1. Export Daily Report")
    print("2. Export Weekly Report")
    print("3. Export Monthly Report")
    print("4. Back to Main Menu")
    
    choice = input("Enter choice: ").strip()
    
    exporter = ExcelExporter()
    
    if choice == '1':
        date = input("Enter date (YYYY-MM-DD): ").strip()
        report = DailyReport()
        data = report.generate(date)
        filepath = exporter.export_daily_report(data)
        print(f"\n✅ Daily report exported to: {filepath}")
    
    elif choice == '2':
        report = WeeklyReport()
        data = report.generate()
        filepath = exporter.export_weekly_report(data)
        print(f"\n✅ Weekly report exported to: {filepath}")
    
    elif choice == '3':
        year = int(input("Enter year (e.g., 2026): "))
        month = int(input("Enter month (1-12): "))
        report = MonthlyReport()
        data = report.get_monthly_data(year, month)
        filepath = exporter.export_monthly_report(data)
        print(f"\n✅ Monthly report exported to: {filepath}")
    
    elif choice == '4':
        return
    else:
        print("\n❌ Invalid choice.")

def view_purchase_items():
    print("\n--- Purchase Items ---")
    from services.purchase_service import PurchaseService
    service = PurchaseService()
    items = service.get_all_purchase_items()
    
    if not items:
        print("No purchase items found.")
        return
    
    print(f"\n{'ID':<5} {'Purchase ID':<12} {'Product':<30} {'Qty':<6} {'Cost Price':<12} {'Line Total':<12}")
    print("-" * 85)
    for item in items:
        print(f"{item[0]:<5} {item[1]:<12} {item[2][:28]:<30} {item[3]:<6} ₹{item[4]:<11.2f} ₹{item[5]:<11.2f}")

def add_new_product():
    print("\n--- Add New Product ---")
    print("Enter product details:")
    
    product_id = input("Product ID (e.g., 1001): ").strip()
    product_name = input("Product Name: ").strip()
    category = input("Category: ").strip()
    brand = input("Brand: ").strip()
    supplier = input("Supplier: ").strip()
    cost_price = float(input("Cost Price: "))
    selling_price = float(input("Selling Price: "))
    opening_stock = int(input("Opening Stock: "))
    current_stock = int(input("Current Stock: "))
    minimum_stock = int(input("Minimum Stock: "))
    status = input("Status (Active/Inactive): ").strip() or "Active"
    
    from models.product import Product
    from services.product_service import ProductService
    
    new_product = Product(
        product_id, product_name, category, brand, supplier,
        cost_price, selling_price, opening_stock, current_stock,
        minimum_stock, status
    )
    
    service = ProductService()
    if service.add_product(new_product):
        print(f"\n✅ Product {product_id} added successfully!")
    else:
        print(f"\n❌ Failed to add product {product_id}.")

def update_product():
    print("\n--- Update Product ---")
    product_id = input("Enter Product ID to update: ").strip()
    
    from models.product import Product
    from services.product_service import ProductService
    service = ProductService()
    
    existing = service.get_product(product_id)
    if not existing:
        print(f"❌ Product {product_id} not found.")
        return
    
    print(f"Current Name: {existing.product_name}")
    product_name = input("New Product Name (press Enter to keep): ").strip() or existing.product_name
    print(f"Current Cost Price: {existing.cost_price}")
    cost_price = float(input("New Cost Price (press Enter to keep): ").strip() or existing.cost_price)
    print(f"Current Selling Price: {existing.selling_price}")
    selling_price = float(input("New Selling Price (press Enter to keep): ").strip() or existing.selling_price)
    print(f"Current Stock: {existing.current_stock}")
    current_stock = int(input("New Stock (press Enter to keep): ").strip() or existing.current_stock)
    
    updated_product = Product(
        existing.product_id, product_name, existing.category, existing.brand, existing.supplier,
        cost_price, selling_price, existing.opening_stock, current_stock,
        existing.minimum_stock, existing.status
    )
    
    if service.update_product(updated_product):
        print(f"✅ Product {product_id} updated successfully!")
    else:
        print(f"❌ Failed to update product {product_id}.")

def delete_product():
    print("\n--- Delete Product ---")
    product_id = input("Enter Product ID to delete: ").strip()
    
    from services.product_service import ProductService
    service = ProductService()
    
    confirm = input(f"Are you sure you want to delete product {product_id}? (yes/no): ")
    if confirm.lower() != 'yes':
        print("❌ Deletion cancelled.")
        return
    
    if service.delete_product(product_id):
        print(f"✅ Product {product_id} deleted successfully!")
    else:
        print(f"❌ Failed to delete product {product_id}.")

def view_customers():
    print("\n--- Customer List ---")
    from services.customer_service import CustomerService
    service = CustomerService()
    customers = service.get_all_customers()
    
    if not customers:
        print("No customers found.")
        return
    
    print(f"\n{'ID':<8} {'Name':<20} {'Phone':<12} {'Email':<25} {'City':<12} {'Type':<10}")
    print("-" * 95)
    for c in customers:
        print(f"{c.customer_id:<8} {c.customer_name:<20} {c.phone:<12} {c.email:<25} {c.city:<12} {c.customer_type:<10}")

def add_customer():
    print("\n--- Add Customer ---")
    customer_id = input("Customer ID (e.g., C011): ").strip()
    customer_name = input("Customer Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    city = input("City: ").strip()
    customer_type = input("Customer Type (Regular/Premium/Wholesale): ").strip() or "Regular"
    
    from models.customer import Customer
    from services.customer_service import CustomerService
    
    new_customer = Customer(customer_id, customer_name, phone, email, city, customer_type)
    service = CustomerService()
    if service.add_customer(new_customer):
        print(f"✅ Customer {customer_id} added successfully!")
    else:
        print(f"❌ Failed to add customer {customer_id}.")

def update_customer():
    print("\n--- Update Customer ---")
    customer_id = input("Enter Customer ID to update: ").strip()
    
    from models.customer import Customer
    from services.customer_service import CustomerService
    service = CustomerService()
    
    existing = service.get_customer(customer_id)
    if not existing:
        print(f"❌ Customer {customer_id} not found.")
        return
    
    print(f"Current Name: {existing.customer_name}")
    customer_name = input("New Name (press Enter to keep): ").strip() or existing.customer_name
    print(f"Current Phone: {existing.phone}")
    phone = input("New Phone (press Enter to keep): ").strip() or existing.phone
    print(f"Current Email: {existing.email}")
    email = input("New Email (press Enter to keep): ").strip() or existing.email
    print(f"Current City: {existing.city}")
    city = input("New City (press Enter to keep): ").strip() or existing.city
    print(f"Current Type: {existing.customer_type}")
    customer_type = input("New Type (press Enter to keep): ").strip() or existing.customer_type
    
    updated_customer = Customer(customer_id, customer_name, phone, email, city, customer_type)
    if service.update_customer(updated_customer):
        print(f"✅ Customer {customer_id} updated successfully!")
    else:
        print(f"❌ Failed to update customer {customer_id}.")

def delete_customer():
    print("\n--- Delete Customer ---")
    customer_id = input("Enter Customer ID to delete: ").strip()
    
    from services.customer_service import CustomerService
    service = CustomerService()
    
    confirm = input(f"Are you sure you want to delete customer {customer_id}? (yes/no): ")
    if confirm.lower() != 'yes':
        print("❌ Deletion cancelled.")
        return
    
    if service.delete_customer(customer_id):
        print(f"✅ Customer {customer_id} deleted successfully!")
    else:
        print(f"❌ Failed to delete customer {customer_id}.")

def view_suppliers():
    print("\n--- Supplier List ---")
    from services.supplier_service import SupplierService
    service = SupplierService()
    suppliers = service.get_all_suppliers()
    
    if not suppliers:
        print("No suppliers found.")
        return
    
    print(f"\n{'ID':<8} {'Name':<20} {'Phone':<12} {'City':<12}")
    print("-" * 55)
    for s in suppliers:
        print(f"{s.supplier_id:<8} {s.supplier_name:<20} {s.phone:<12} {s.city:<12}")

def add_supplier():
    print("\n--- Add Supplier ---")
    supplier_id = input("Supplier ID (e.g., S011): ").strip()
    supplier_name = input("Supplier Name: ").strip()
    phone = input("Phone: ").strip()
    city = input("City: ").strip()
    
    from models.supplier import Supplier
    from services.supplier_service import SupplierService
    
    new_supplier = Supplier(supplier_id, supplier_name, phone, city)
    service = SupplierService()
    if service.add_supplier(new_supplier):
        print(f"✅ Supplier {supplier_id} added successfully!")
    else:
        print(f"❌ Failed to add supplier {supplier_id}.")

def update_supplier():
    print("\n--- Update Supplier ---")
    supplier_id = input("Enter Supplier ID to update: ").strip()
    
    from models.supplier import Supplier
    from services.supplier_service import SupplierService
    service = SupplierService()
    
    existing = service.get_supplier(supplier_id)
    if not existing:
        print(f"❌ Supplier {supplier_id} not found.")
        return
    
    print(f"Current Name: {existing.supplier_name}")
    supplier_name = input("New Name (press Enter to keep): ").strip() or existing.supplier_name
    print(f"Current Phone: {existing.phone}")
    phone = input("New Phone (press Enter to keep): ").strip() or existing.phone
    print(f"Current City: {existing.city}")
    city = input("New City (press Enter to keep): ").strip() or existing.city
    
    updated_supplier = Supplier(supplier_id, supplier_name, phone, city)
    if service.update_supplier(updated_supplier):
        print(f"✅ Supplier {supplier_id} updated successfully!")
    else:
        print(f"❌ Failed to update supplier {supplier_id}.")

def delete_supplier():
    print("\n--- Delete Supplier ---")
    supplier_id = input("Enter Supplier ID to delete: ").strip()
    
    from services.supplier_service import SupplierService
    service = SupplierService()
    
    confirm = input(f"Are you sure you want to delete supplier {supplier_id}? (yes/no): ")
    if confirm.lower() != 'yes':
        print("❌ Deletion cancelled.")
        return
    
    if service.delete_supplier(supplier_id):
        print(f"✅ Supplier {supplier_id} deleted successfully!")
    else:
        print(f"❌ Failed to delete supplier {supplier_id}.")

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-22): ").strip()
        
        if choice == '1':
            initialize_database()
        elif choice == '2':
            import_data()
        elif choice == '3':
            view_all_products()
        elif choice == '4':
            add_new_product()
        elif choice == '5':
            record_sale()
        elif choice == '6':
            record_purchase()
        elif choice == '7':
            view_reports()
        elif choice == '8':
            check_stock_status()
        elif choice == '9':
            export_to_excel()
        elif choice == '10':
            print("\n--- Monthly Comparison ---")
            year = int(input("Enter year (e.g., 2026): "))
            month = int(input("Enter month (1-12): "))
            report = MonthlyReport()
            comparison = report.compare_months(year, month)
            report.print_comparison(comparison)
        elif choice == '11':
            view_purchase_items()
        elif choice == '12':
            view_customers()
        elif choice == '13':
            add_customer()
        elif choice == '14':
            update_customer()
        elif choice == '15':
            delete_customer()
        elif choice == '16':
            view_suppliers()
        elif choice == '17':
            add_supplier()
        elif choice == '18':
            update_supplier()
        elif choice == '19':
            delete_supplier()
        elif choice == '20':
            update_product()
        elif choice == '21':
            delete_product()
        elif choice == '22':
            print("\nThank you for using ABC Super Store System!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please enter a number between 1-22.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()