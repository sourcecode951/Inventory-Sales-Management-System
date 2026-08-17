from datetime import datetime, timedelta

class DateUtils:
    @staticmethod
    def get_today():
        return datetime.now().strftime('%Y-%m-%d')
    
    @staticmethod
    def get_current_week_start():
        today = datetime.now()
        start = today - timedelta(days=today.weekday())
        return start.strftime('%Y-%m-%d')
    
    @staticmethod
    def get_current_week_end():
        today = datetime.now()
        start = today - timedelta(days=today.weekday())
        end = start + timedelta(days=6)
        return end.strftime('%Y-%m-%d')
    
    @staticmethod
    def get_month_start(year, month):
        return f"{year}-{month:02d}-01"
    
    @staticmethod
    def get_month_end(year, month):
        if month == 12:
            return f"{year+1}-01-01"
        return f"{year}-{month+1:02d}-01"
    
    @staticmethod
    def parse_date(date_str):
        return datetime.strptime(date_str, '%Y-%m-%d')