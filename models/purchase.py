class Purchase:
    def __init__(self, purchase_id, purchase_date, supplier_id, total_amount):
        self.purchase_id = purchase_id
        self.purchase_date = purchase_date
        self.supplier_id = supplier_id
        self.total_amount = float(total_amount) if total_amount else 0.0