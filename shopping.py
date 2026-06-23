# Shopping Cart Management System Using OOP in Python

class Product:
    def __init__(self, product_id, product_name, price, category):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.category = category

    def display_product(self):
        print(f"ID: {self.product_id}, Name: {self.product_name}, "
              f"Price: ₹{self.price}, Category: {self.category}")


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def calculate_item_total(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_product(self, product, quantity):
        self.cart.append(CartItem(product, quantity))
        print(f"{product.product_name} added to cart.")

    def remove_product(self, product_name):
        for item in self.cart:
            if item.product.product_name.lower() == product_name.lower():
                self.cart.remove(item)
                print(f"{product_name} removed from cart.")
                return
        print("Product not found!")

    def update_quantity(self, product_name, new_quantity):
        for item in self.cart:
            if item.product.product_name.lower() == product_name.lower():
                item.quantity = new_quantity
                print(f"Quantity updated for {product_name}.")
                return
        print("Product not found!")

    def view_cart(self):
        print("\n----- CART DETAILS -----")
        for item in self.cart:
            print(f"{item.product.product_name} | "
                  f"Price: ₹{item.product.price} | "
                  f"Quantity: {item.quantity} | "
                  f"Total: ₹{item.calculate_item_total()}")

    def calculate_total(self):
        total = 0
        for item in self.cart:
            total += item.calculate_item_total()
        return total

    def apply_discount(self, total):
        discount = 0

        if total > 10000:
            discount = total * 0.15
        elif total > 5000:
            discount = total * 0.10

        return discount

    def generate_invoice(self):
        print("\n========== INVOICE ==========")
        self.view_cart()

        subtotal = self.calculate_total()
        discount = self.apply_discount(subtotal)
        final_amount = subtotal - discount

        print("\nSubtotal =", f"₹{subtotal}")
        print("Discount =", f"₹{discount}")
        print("Final Amount =", f"₹{final_amount}")
        print("=============================")


# ---------------- MAIN PROGRAM ----------------

# Products
p1 = Product(101, "Laptop", 50000, "Electronics")
p2 = Product(102, "Mouse", 500, "Accessories")
p3 = Product(103, "Keyboard", 1500, "Accessories")

# Shopping Cart
cart = ShoppingCart()

# Add products
cart.add_product(p1, 1)
cart.add_product(p2, 2)
cart.add_product(p3, 1)

# Generate Invoice
cart.generate_invoice()