class Supplier:
    def __init__(self, supplier_id, supplier_name, phone, city):
        self.supplier_id = supplier_id
        self.supplier_name = supplier_name
        self.phone = phone
        self.city = city
    
    def __str__(self):
        return f"{self.supplier_id}: {self.supplier_name}"


