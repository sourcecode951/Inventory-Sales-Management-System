class Customer:
    def __init__(self, customer_id, customer_name, phone, email, city, customer_type):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.phone = phone
        self.email = email
        self.city = city
        self.customer_type = customer_type
    
    def __str__(self):
        return f"{self.customer_id}: {self.customer_name} ({self.customer_type})"