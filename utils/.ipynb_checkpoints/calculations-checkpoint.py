class Calculations:
    @staticmethod
    def calculate_profit(revenue, cost):
        return revenue - cost
    
    @staticmethod
    def calculate_profit_percentage(profit, revenue):
        if revenue == 0:
            return 0
        return (profit / revenue) * 100
    
    @staticmethod
    def calculate_average_order_value(revenue, orders):
        if orders == 0:
            return 0
        return revenue / orders
    
    @staticmethod
    def calculate_growth_rate(current, previous):
        if previous == 0:
            return 0
        return ((current - previous) / previous) * 100
    
    @staticmethod
    def calculate_line_total(quantity, price):
        return quantity * price