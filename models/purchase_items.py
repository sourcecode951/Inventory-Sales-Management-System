class PurchaseItem:
    def __init__(self, item_id, purchase_id, product_id, quantity, cost_price, line_total):
        self.item_id = item_id
        self.purchase_id = purchase_id
        self.product_id = product_id
        self.quantity = int(quantity) if quantity else 0
        self.cost_price = float(cost_price) if cost_price else 0.0
        self.line_total = float(line_total) if line_total else 0.0