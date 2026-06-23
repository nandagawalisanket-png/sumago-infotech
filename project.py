#1.shopping cart:
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_item(self, product):
        self.cart.append(product)
        print(product.name, "added to cart.")

    def remove_item(self, product_name):
        for product in self.cart:
            if product.name == product_name:
                self.cart.remove(product)
                print(product_name, "removed from cart.")
                return
        print("Item not found in cart.")

    def view_cart(self):
        if not self.cart:
            print("Cart is empty.")
            return

        print("\nItems in Cart:")
        for product in self.cart:
            print(f"{product.name} - ₹{product.price}")

    def generate_bill(self):
        total = sum(product.price for product in self.cart)

        discount = 0
        if total >= 5000:
            discount = total * 0.10  # 10% discount

        final_amount = total - discount

        print("\n------ BILL ------")
        print("Total Amount : ₹", total)
        print("Discount     : ₹", discount)
        print("Final Amount : ₹", final_amount)
        print("------------------")


# Main Program
cart = ShoppingCart()

while True:
    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. View Cart")
    print("4. Generate Bill")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        product = Product(name, price)
        cart.add_item(product)

    elif choice == 2:
        name = input("Enter product name to remove: ")
        cart.remove_item(name)

    elif choice == 3:
        cart.view_cart()

    elif choice == 4:
        cart.generate_bill()

    elif choice == 5:
        print("Thank You for Shopping!")
        break

    else:
        print("Invalid Choice!")

 #2 bussiness scenario:
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)

    def display_invoice(self):
        print("\n========== INVOICE ==========")
        print("Product\tPrice\tQty\tTotal")

        subtotal = 0

        for product in self.items:
            total = product.total_price()
            subtotal += total
            print(f"{product.name}\t{product.price}\t{product.quantity}\t{total}")

        # Discount Rules
        if subtotal >= 5000:
            discount = subtotal * 0.10  # 10%
        elif subtotal >= 2000:
            discount = subtotal * 0.05  # 5%
        else:
            discount = 0

        final_amount = subtotal - discount

        print("\n-----------------------------")
        print("Subtotal      :", subtotal)
        print("Discount      :", discount)
        print("Payable Amount:", final_amount)
        print("=============================")


# Main Program
cart = ShoppingCart()

n = int(input("Enter number of products: "))

for i in range(n):
    print(f"\nEnter details of Product {i+1}")
    name = input("Product Name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    product = Product(name, price, quantity)
    cart.add_product(product)

cart.display_invoice()   

# 3 functional requirement
class Product:
    def __init__(self, product_id, name, price, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category


class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity):
        if product.product_id in self.cart:
            self.cart[product.product_id]["quantity"] += quantity
        else:
            self.cart[product.product_id] = {
                "product": product,
                "quantity": quantity
            }
        print("Product added successfully!")

    def remove_product(self, product_id):
        if product_id in self.cart:
            del self.cart[product_id]
            print("Product removed successfully!")
        else:
            print("Product not found in cart.")

    def update_quantity(self, product_id, quantity):
        if product_id in self.cart:
            self.cart[product_id]["quantity"] = quantity
            print("Quantity updated successfully!")
        else:
            print("Product not found in cart.")

    def display_cart(self):
        print("\n------ CART DETAILS ------")
        total = 0

        for item in self.cart.values():
            product = item["product"]
            qty = item["quantity"]
            amount = product.price * qty
            total += amount

            print(
                f"ID:{product.product_id} | "
                f"Name:{product.name} | "
                f"Category:{product.category} | "
                f"Price:₹{product.price} | "
                f"Qty:{qty} | "
                f"Total:₹{amount}"
            )

        print("Cart Total = ₹", total)

    def generate_invoice(self):
        subtotal = 0

        print("\n========== INVOICE ==========")
        print("ID\tName\tQty\tPrice\tAmount")

        for item in self.cart.values():
            product = item["product"]
            qty = item["quantity"]
            amount = product.price * qty
            subtotal += amount

            print(
                f"{product.product_id}\t"
                f"{product.name}\t"
                f"{qty}\t"
                f"{product.price}\t"
                f"{amount}"
            )

        # Discount Rules
        if subtotal > 10000:
            discount = subtotal * 0.15
        elif subtotal > 5000:
            discount = subtotal * 0.10
        else:
            discount = 0

        final_amount = subtotal - discount

        print("\n----------------------------")
        print("Subtotal      : ₹", subtotal)
        print("Discount      : ₹", discount)
        print("Final Amount  : ₹", final_amount)
        print("============================")


# Main Program
cart = ShoppingCart()

while True:
    print("\n1. Add Product")
    print("2. Remove Product")
    print("3. Update Quantity")
    print("4. Display Cart")
    print("5. Generate Invoice")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))
        category = input("Enter Category: ")
        qty = int(input("Enter Quantity: "))

        p = Product(pid, name, price, category)
        cart.add_product(p, qty)

    elif choice == 2:
        pid = int(input("Enter Product ID to Remove: "))
        cart.remove_product(pid)

    elif choice == 3:
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter New Quantity: "))
        cart.update_quantity(pid, qty)

    elif choice == 4:
        cart.display_cart()

    elif choice == 5:
        cart.generate_invoice()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

 #4
class Product:
    def __init__(self, product_id, product_name, price, category):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.category = category

    def display_product(self):
        print(f"ID: {self.product_id}")
        print(f"Name: {self.product_name}")
        print(f"Price: ₹{self.price}")
        print(f"Category: {self.category}")


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def calculate_item_total(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product, quantity):
        self.items.append(CartItem(product, quantity))

    def remove_product(self, product_id):
        self.items = [item for item in self.items
                      if item.product.product_id != product_id]

    def update_quantity(self, product_id, quantity):
        for item in self.items:
            if item.product.product_id == product_id:
                item.quantity = quantity

    def view_cart(self):
        print("\nCart Contents:")
        for item in self.items:
            print(f"{item.product.product_name} "
                  f"Qty={item.quantity} "
                  f"Total=₹{item.calculate_item_total()}")

    def calculate_total(self):
        return sum(item.calculate_item_total() for item in self.items)

    def apply_discount(self):
        total = self.calculate_total()

        if total > 10000:
            discount = total * 0.15
        elif total > 5000:
            discount = total * 0.10
        else:
            discount = 0

        return discount

    def generate_invoice(self):
        print("\n===== INVOICE =====")

        for item in self.items:
            print(f"{item.product.product_name} "
                  f"x {item.quantity} = "
                  f"₹{item.calculate_item_total()}")

        subtotal = self.calculate_total()
        discount = self.apply_discount()
        final_amount = subtotal - discount

        print("\nSubtotal = ₹", subtotal)
        print("Discount = ₹", discount)
        print("Final Amount = ₹", final_amount)


# Sample Input
p1 = Product(101, "Laptop", 50000, "Electronics")
p2 = Product(102, "Mouse", 500, "Accessories")
p3 = Product(103, "Keyboard", 1500, "Accessories")

cart = ShoppingCart()

cart.add_product(p1, 1)
cart.add_product(p2, 2)
cart.add_product(p3, 1)

cart.generate_invoice()
       