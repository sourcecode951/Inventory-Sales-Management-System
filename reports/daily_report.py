import sqlite3
import os
from config import DB_PATH

class DailyReport:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def generate(self, date):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM sales WHERE sale_date = ?', (date,))
        total_orders = cursor.fetchone()[0]
        
        cursor.execute('SELECT SUM(quantity) FROM sale_items si JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date = ?', (date,))
        total_units = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT SUM(total_amount) FROM sales WHERE sale_date = ?', (date,))
        total_revenue = cursor.fetchone()[0] or 0.0
        
        cursor.execute('SELECT SUM(si.quantity * p.cost_price) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date = ?', (date,))
        total_cost = cursor.fetchone()[0] or 0.0
        
        gross_profit = total_revenue - total_cost
        profit_percentage = (gross_profit / total_revenue * 100) if total_revenue > 0 else 0
        avg_order_value = (total_revenue / total_orders) if total_orders > 0 else 0
        
        cursor.execute('SELECT p.product_name, SUM(si.quantity) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date = ? GROUP BY p.product_id ORDER BY SUM(si.quantity) DESC LIMIT 1', (date,))
        best_product = cursor.fetchone()
        
        conn.close()
        return {
            'date': date, 'total_orders': total_orders, 'total_units': total_units,
            'total_revenue': total_revenue, 'total_cost': total_cost, 'gross_profit': gross_profit,
            'profit_percentage': profit_percentage, 'avg_order_value': avg_order_value,
            'best_product': best_product[0] if best_product else 'None',
            'best_product_units': best_product[1] if best_product else 0
        }
    
    def print_report(self, data):
        print(f"\n{'='*50}\nDAILY REPORT - {data['date']}\n{'='*50}")
        print(f"Orders:          {data['total_orders']}\nUnits Sold:      {data['total_units']}\n")
        print(f"Revenue:      ₹{data['total_revenue']:,.2f}\nCost:         ₹{data['total_cost']:,.2f}\nProfit:       ₹{data['gross_profit']:,.2f}\nProfit %:     {data['profit_percentage']:.2f}%\nAvg Order:    ₹{data['avg_order_value']:,.2f}\n")
        print(f"Best Product:  {data['best_product']}\nUnits Sold:    {data['best_product_units']}\n{'='*50}")