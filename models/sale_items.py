class SaleItem:
    def __init__(self, item_id, sale_id, product_id, quantity, selling_price, line_total):
        self.item_id = item_id
        self.sale_id = sale_id
        self.product_id = product_id
        self.quantity = int(quantity) if quantity else 0
        self.selling_price = float(selling_price) if selling_price else 0.0
        self.line_total = float(line_total) if line_total else 0.0