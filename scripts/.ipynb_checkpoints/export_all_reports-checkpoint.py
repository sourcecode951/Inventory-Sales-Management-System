import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from reports.daily_report import DailyReport
from reports.weekly_report import WeeklyReport
from reports.monthly_report import MonthlyReport
from datetime import datetime

def export_all():
    today = datetime.now().strftime('%Y-%m-%d')
    
    print("Exporting Daily Report...")
    daily = DailyReport()
    data = daily.generate(today)
    daily.print_report(data)
    
    print("\nExporting Weekly Report...")
    weekly = WeeklyReport()
    data = weekly.generate()
    weekly.print_report(data)
    
    print("\nExporting Monthly Report...")
    monthly = MonthlyReport()
    year = datetime.now().year
    month = datetime.now().month
    data = monthly.get_monthly_data(year, month)
    print(f"\n{'='*50}")
    print(f"MONTHLY REPORT - {month}/{year}")
    print('='*50)
    print(f"Orders:     {data['orders']}")
    print(f"Units:      {data['units']}")
    print(f"Revenue:    ₹{data['revenue']:,.2f}")
    print(f"Profit:     ₹{data['profit']:,.2f}")
    print(f"Profit %:   {data['profit_percentage']:.2f}%")
    print('='*50)

if __name__ == "__main__":
    export_all()