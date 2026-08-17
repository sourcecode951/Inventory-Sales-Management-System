import sqlite3
import os
from datetime import datetime, timedelta
from config import DB_PATH

class WeeklyReport:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def generate(self, start_date=None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if start_date is None:
            today = datetime.now()
            start_date = today - timedelta(days=today.weekday())
            start_date = start_date.strftime('%Y-%m-%d')
        
        start_dt = datetime.strptime(start_date, '%Y-%m-%d')
        end_date = (start_dt + timedelta(days=6)).strftime('%Y-%m-%d')

        cursor.execute('SELECT COUNT(*) FROM sales WHERE sale_date >= ? AND sale_date <= ?', (start_date, end_date))
        total_orders = cursor.fetchone()[0]

        cursor.execute('SELECT SUM(si.quantity) FROM sale_items si JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date <= ?', (start_date, end_date))
        total_units = cursor.fetchone()[0] or 0

        cursor.execute('SELECT SUM(total_amount) FROM sales WHERE sale_date >= ? AND sale_date <= ?', (start_date, end_date))
        total_revenue = cursor.fetchone()[0] or 0.0

        cursor.execute('SELECT SUM(si.quantity * p.cost_price) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date <= ?', (start_date, end_date))
        total_cost = cursor.fetchone()[0] or 0.0

        gross_profit = total_revenue - total_cost
        profit_percentage = (gross_profit / total_revenue * 100) if total_revenue > 0 else 0
        avg_order_value = (total_revenue / total_orders) if total_orders > 0 else 0
        avg_daily_revenue = total_revenue / 7

        cursor.execute('SELECT sale_date, SUM(total_amount) FROM sales WHERE sale_date >= ? AND sale_date <= ? GROUP BY sale_date ORDER BY SUM(total_amount) DESC LIMIT 1', (start_date, end_date))
        best_day = cursor.fetchone()

        cursor.execute('SELECT sale_date, SUM(total_amount) FROM sales WHERE sale_date >= ? AND sale_date <= ? GROUP BY sale_date ORDER BY SUM(total_amount) ASC LIMIT 1', (start_date, end_date))
        worst_day = cursor.fetchone()

        cursor.execute('SELECT p.category, SUM(si.line_total) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date <= ? GROUP BY p.category ORDER BY SUM(si.line_total) DESC LIMIT 1', (start_date, end_date))
        best_category = cursor.fetchone()

        cursor.execute('SELECT p.product_name, SUM(si.quantity) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date <= ? GROUP BY p.product_id ORDER BY SUM(si.quantity) DESC LIMIT 1', (start_date, end_date))
        best_product = cursor.fetchone()

        conn.close()

        return {
            'start_date': start_date, 'end_date': end_date,
            'total_orders': total_orders, 'total_units': total_units,
            'total_revenue': total_revenue, 'total_cost': total_cost,
            'gross_profit': gross_profit, 'profit_percentage': profit_percentage,
            'avg_order_value': avg_order_value, 'avg_daily_revenue': avg_daily_revenue,
            'best_day': best_day[0] if best_day else 'None',
            'best_day_revenue': best_day[1] if best_day else 0,
            'worst_day': worst_day[0] if worst_day else 'None',
            'worst_day_revenue': worst_day[1] if worst_day else 0,
            'best_category': best_category[0] if best_category else 'None',
            'best_category_revenue': best_category[1] if best_category else 0,
            'best_product': best_product[0] if best_product else 'None',
            'best_product_units': best_product[1] if best_product else 0
        }

    def print_report(self, data):
        print(f"\n{'='*50}")
        print(f"WEEKLY REPORT")
        print(f"Week: {data['start_date']} to {data['end_date']}")
        print('='*50)
        print(f"Orders:          {data['total_orders']}")
        print(f"Units Sold:      {data['total_units']}")
        print()
        print(f"Revenue:      ₹{data['total_revenue']:,.2f}")
        print(f"Cost:         ₹{data['total_cost']:,.2f}")
        print(f"Profit:       ₹{data['gross_profit']:,.2f}")
        print(f"Profit %:     {data['profit_percentage']:.2f}%")
        print(f"Avg Order:    ₹{data['avg_order_value']:,.2f}")
        print(f"Avg Daily:    ₹{data['avg_daily_revenue']:,.2f}")
        print()
        print(f"Best Day:     {data['best_day']} (₹{data['best_day_revenue']:,.2f})")
        print(f"Worst Day:    {data['worst_day']} (₹{data['worst_day_revenue']:,.2f})")
        print()
        print(f"Best Category: {data['best_category']} (₹{data['best_category_revenue']:,.2f})")
        print(f"Best Product:  {data['best_product']} ({data['best_product_units']} units)")
        print('='*50)