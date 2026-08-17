from datetime import datetime

class ValidationService:
    @staticmethod
    def is_valid_product_id(product_id):
        return product_id is not None and product_id.strip() != ""
    
    @staticmethod
    def is_valid_price(price):
        try:
            return float(price) >= 0
        except:
            return False
    
    @staticmethod
    def is_valid_quantity(quantity):
        try:
            return int(quantity) >= 0
        except:
            return False
    
    @staticmethod
    def is_valid_date(date_str):
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except:
            return False
    
    @staticmethod
    def is_valid_email(email):
        return '@' in email and '.' in email
    
    @staticmethod
    def is_valid_phone(phone):
        return phone.replace('+', '').replace('-', '').isdigit()
    
    @staticmethod
    def is_valid_payment_method(method):
        return method in ['Cash', 'Card', 'UPI']