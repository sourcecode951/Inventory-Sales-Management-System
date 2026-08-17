import pandas as pd
import sqlite3
import os
from datetime import datetime
from config import DB_PATH

class ExcelExporter:
    def __init__(self, output_dir=None):
        if output_dir is None:
            self.output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output', 'excel_reports')
        else:
            self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def export_daily_report(self, daily_data, filename=None):
        if filename is None:
            filename = f"daily_report_{daily_data['date']}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        summary_data = {
            'Metric': ['Date', 'Total Orders', 'Total Units Sold', 'Total Revenue', 'Total Cost', 'Gross Profit', 'Profit %', 'Average Order Value', 'Best Product', 'Best Product Units'],
            'Value': [
                daily_data['date'], daily_data['total_orders'], daily_data['total_units'],
                daily_data['total_revenue'], daily_data['total_cost'], daily_data['gross_profit'],
                f"{daily_data['profit_percentage']:.2f}%", daily_data['avg_order_value'],
                daily_data['best_product'], daily_data['best_product_units']
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            df_summary.to_excel(writer, sheet_name='Daily Summary', index=False)
        return filepath

    def export_weekly_report(self, weekly_data, filename=None):
        if filename is None:
            filename = f"weekly_report_{weekly_data['start_date']}_to_{weekly_data['end_date']}.xlsx"
        filepath = os.path.join(self.output_dir, filename)
        summary_data = {
            'Metric': ['Start Date', 'End Date', 'Total Orders', 'Total Units Sold', 'Total Revenue', 'Total Cost', 'Gross Profit', 'Profit %', 'Average Order Value', 'Average Daily Revenue', 'Best Day', 'Worst Day', 'Best Category', 'Best Product'],
            'Value': [
                weekly_data['start_date'], weekly_data['end_date'], weekly_data['total_orders'],
                weekly_data['total_units'], weekly_data['total_revenue'], weekly_data['total_cost'],
                weekly_data['gross_profit'], f"{weekly_data['profit_percentage']:.2f}%",
                weekly_data['avg_order_value'], weekly_data['avg_daily_revenue'],
                f"{weekly_data['best_day']} (₹{weekly_data['best_day_revenue']:,.2f})",
                f"{weekly_data['worst_day']} (₹{weekly_data['worst_day_revenue']:,.2f})",
                weekly_data['best_category'], weekly_data['best_product']
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            df_summary.to_excel(writer, sheet_name='Weekly Summary', index=False)
        return filepath

    def export_monthly_report(self, monthly_data, filename=None):
        if filename is None:
            filename = f"monthly_report_{monthly_data['year']}_{monthly_data['month']:02d}.xlsx"
        filepath = os.path.join(self.output_dir, filename)
        summary_data = {
            'Metric': ['Month', 'Year', 'Total Orders', 'Total Units Sold', 'Total Revenue', 'Total Cost', 'Gross Profit', 'Profit %', 'Average Order Value', 'Top Product', 'Top Product Qty', 'Top Product Revenue'],
            'Value': [
                monthly_data['month'], monthly_data['year'], monthly_data['orders'],
                monthly_data['units'], monthly_data['revenue'], monthly_data['cost'],
                monthly_data['profit'], f"{monthly_data['profit_percentage']:.2f}%",
                monthly_data['avg_order'], monthly_data['top_product'],
                monthly_data['top_product_qty'], monthly_data['top_product_revenue']
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        
        conn = sqlite3.connect(DB_PATH)
        low_stock_df = pd.read_sql_query("SELECT product_id, product_name, current_stock, minimum_stock FROM products WHERE current_stock < minimum_stock", conn)
        out_of_stock_df = pd.read_sql_query("SELECT product_id, product_name, current_stock FROM products WHERE current_stock = 0", conn)
        conn.close()
        
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            df_summary.to_excel(writer, sheet_name='Executive Summary', index=False)
            low_stock_df.to_excel(writer, sheet_name='Low Stock Products', index=False)
            out_of_stock_df.to_excel(writer, sheet_name='Out of Stock Products', index=False)
        return filepath

if __name__ == "__main__":
    exporter = ExcelExporter()
    print(f"✅ Excel reports will be saved to: {exporter.output_dir}")