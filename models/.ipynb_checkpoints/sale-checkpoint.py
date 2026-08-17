class Sale:
    def __init__(self, sale_id, sale_date, customer_id, total_amount, discount, payment_method):
        self.sale_id = sale_id
        self.sale_date = sale_date
        self.customer_id = customer_id
        self.total_amount = float(total_amount) if total_amount else 0.0
        self.discount = float(discount) if discount else 0.0
        self.payment_method = payment_method