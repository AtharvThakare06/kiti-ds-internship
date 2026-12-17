class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def __repr__(self):
        return (f"Product(id={self.product_id}, name='{self.name}', "f"price={self.price}, stock={self.stock})")


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, product, quantity=1):
        if quantity <= 0:
            print("Quantity must be at least 1.")
            return

        current_qty = self.items[product.product_id]["qty"] if product.product_id in self.items else 0
        total_requested = current_qty + quantity

        if total_requested > product.stock:
            print(f"Only {product.stock} unit of '{product.name}' available in stock ")
            return

        if product.product_id in self.items:
            self.items[product.product_id]["qty"] = total_requested
        else:
            self.items[product.product_id] = {"product": product, "qty": quantity}

        print(f"Added {quantity} x '{product.name}' to cart.")

    def remove(self, product, quantity=None):
        if product.product_id not in self.items:
            print(f"'{product.name}' is not in the cart.")
            return

        if quantity is None or quantity >= self.items[product.product_id]["qty"]:
            del self.items[product.product_id]
            print(f"Removed '{product.name}' from cart.")
        elif quantity <= 0:
            print("Quantity to remove must be positive.")
        else:
            self.items[product.product_id]["qty"] -= quantity
            print(f"Removed {quantity} x '{product.name}' from cart.")

    def subtotal(self):
        return sum(entry["product"].price * entry["qty"] for entry in self.items.values())

    def checkout(self, gst=0.18, coupon=None):
        if not self.items:
            print("Cart is empty. Nothing to checkout.")
            return

        sub = self.subtotal()
        discount = 0.0

        if coupon:
            if coupon.upper() == "KITI10":
                discount = min(sub * 0.10, 200.0)
            else:
                print(f"Invalid coupon code '{coupon}'. No discount applied.")

        taxable_amount = sub - discount
        gst_amount = round(taxable_amount * gst, 2)
        final_total = round(taxable_amount + gst_amount, 2)

        print("\n" + "=" * 46)
        print("              CHECKOUT INVOICE")
        print("=" * 46)
        print(f"{'Item':<18} {'Qty':<5} {'Price':<10} {'Total':>10}")
        print("-" * 46)

        for entry in self.items.values():
            prod = entry["product"]
            qty = entry["qty"]
            line_total = prod.price * qty
            print(f"{prod.name:<18} {qty:<5} {prod.price:<9} {line_total:>9}")
            prod.stock -= qty

        print("-" * 46)
        print(f"{'Subtotal':<34} {sub:>9}")
        if discount > 0:
            print(f"{'Discount (KITI10)':<34} -{discount:>8}")
            print(f"{'Taxable Amount':<34} {taxable_amount:>9}")
        print(f"{f'GST ({int(gst * 100)}%)':<34} {gst_amount:>9.2f}")
        print(f"{'GRAND TOTAL':<34} {final_total:>9.2f}")

        self.items.clear()
