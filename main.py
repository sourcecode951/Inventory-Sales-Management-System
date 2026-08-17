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
    print("12. Exit")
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
        print("\n⚠️ LOW STOCK PRODUCTS:")
        for product in low_stock:
            print(f"  {product[0]}: {product[1]} - Stock: {product[2]} (Min: {product[3]})")
    else:
        print("\n✅ No low stock products")
    
    out_of_stock = service.get_out_of_stock_products()
    if out_of_stock:
        print("\n🚫 OUT OF STOCK PRODUCTS:")
        for product in out_of_stock:
            print(f"  {product[0]}: {product[1]}")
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

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-12): ").strip()
        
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
            print("\n--- Record Purchase ---")
            print("Coming soon!")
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
            print("\nThank you for using ABC Super Store System!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please enter a number between 1-12.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()