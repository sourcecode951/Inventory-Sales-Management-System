import sqlite3
import os
from config import DB_PATH

class MonthlyReport:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
    
    def get_monthly_data(self, year, month):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        start_date = f"{year}-{month:02d}-01"
        end_date = f"{year}-{month+1:02d}-01" if month < 12 else f"{year+1}-01-01"
        
        cursor.execute('SELECT COUNT(*), SUM(total_amount), SUM((SELECT SUM(si.quantity * p.cost_price) FROM sale_items si JOIN products p ON si.product_id = p.product_id WHERE si.sale_id = s.sale_id)) FROM sales s WHERE s.sale_date >= ? AND s.sale_date < ?', (start_date, end_date))
        row = cursor.fetchone()
        orders, revenue, cost = row[0] or 0, row[1] or 0.0, row[2] or 0.0
        
        cursor.execute('SELECT SUM(si.quantity) FROM sale_items si JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date < ?', (start_date, end_date))
        units = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT p.product_name, SUM(si.quantity), SUM(si.line_total) FROM sale_items si JOIN products p ON si.product_id = p.product_id JOIN sales s ON si.sale_id = s.sale_id WHERE s.sale_date >= ? AND s.sale_date < ? GROUP BY p.product_id ORDER BY SUM(si.line_total) DESC LIMIT 1', (start_date, end_date))
        top_product = cursor.fetchone()
        conn.close()
        
        profit = revenue - cost
        profit_percentage = (profit / revenue * 100) if revenue > 0 else 0
        avg_order = (revenue / orders) if orders > 0 else 0
        
        return {
            'year': year, 'month': month, 'orders': orders, 'units': units,
            'revenue': revenue, 'cost': cost, 'profit': profit,
            'profit_percentage': profit_percentage, 'avg_order': avg_order,
            'top_product': top_product[0] if top_product else 'None',
            'top_product_qty': top_product[1] if top_product else 0,
            'top_product_revenue': top_product[2] if top_product else 0.0
        }
    
    def compare_months(self, year, month):
        current = self.get_monthly_data(year, month)
        prev_month = 12 if month == 1 else month - 1
        prev_year = year - 1 if month == 1 else year
        previous = self.get_monthly_data(prev_year, prev_month)
        
        revenue_growth = ((current['revenue'] - previous['revenue']) / previous['revenue'] * 100) if previous['revenue'] > 0 else 0
        orders_growth = ((current['orders'] - previous['orders']) / previous['orders'] * 100) if previous['orders'] > 0 else 0
        units_growth = ((current['units'] - previous['units']) / previous['units'] * 100) if previous['units'] > 0 else 0
        profit_growth = ((current['profit'] - previous['profit']) / previous['profit'] * 100) if previous['profit'] > 0 else 0
        
        return {'current': current, 'previous': previous, 'revenue_growth': revenue_growth, 'orders_growth': orders_growth, 'units_growth': units_growth, 'profit_growth': profit_growth}
    
    def print_comparison(self, comparison):
        c, p = comparison['current'], comparison['previous']
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        curr_m, prev_m = months[c['month']-1], months[p['month']-1]
        print(f"\n{'='*70}\nMONTHLY COMPARISON: {curr_m} {c['year']} vs {prev_m} {p['year']}\n{'='*70}")
        print(f"{'Metric':<25} {prev_m:>15} {curr_m:>15} {'Growth':>15}\n{'-'*70}")
        print(f"{'Revenue':<25} ₹{p['revenue']:>13,.2f} ₹{c['revenue']:>13,.2f} {comparison['revenue_growth']:>+13.1f}%")
        print(f"{'Orders':<25} {p['orders']:>15} {c['orders']:>15} {comparison['orders_growth']:>+13.1f}%")
        print(f"{'Units Sold':<25} {p['units']:>15} {c['units']:>15} {comparison['units_growth']:>+13.1f}%")
        print(f"{'Profit':<25} ₹{p['profit']:>13,.2f} ₹{c['profit']:>13,.2f} {comparison['profit_growth']:>+13.1f}%")
        print(f"{'Avg Order':<25} ₹{p['avg_order']:>13,.2f} ₹{c['avg_order']:>13,.2f} {'':>15}\n{'='*70}")