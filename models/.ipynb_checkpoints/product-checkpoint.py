class Product:
    def __init__(self, product_id, product_name, category, brand, supplier, cost_price, selling_price, opening_stock, current_stock, minimum_stock, status):
        self.product_id = product_id
        self.product_name = product_name
        self.category = category
        self.brand = brand
        self.supplier = supplier
        self.cost_price = float(cost_price) if cost_price else 0.0
        self.selling_price = float(selling_price) if selling_price else 0.0
        self.opening_stock = int(opening_stock) if opening_stock else 0
        self.current_stock = int(current_stock) if current_stock else 0
        self.minimum_stock = int(minimum_stock) if minimum_stock else 0
        self.status = status
    
    def __str__(self):
        return f"{self.product_id}: {self.product_name} (Stock: {self.current_stock})"