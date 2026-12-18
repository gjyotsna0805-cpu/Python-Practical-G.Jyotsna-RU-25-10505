
# billing_utils.py

# Add products to cart
def add_to_cart(inventory, cart, code, quantity):

    if code not in inventory:
        print("Product not found!")
        return

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if inventory[code]["stock"] < quantity:
        print("Insufficient stock!")
        return

    inventory[code]["stock"] -= quantity

    cart.append({
        "code": code,
        "name": inventory[code]["name"],
        "price": inventory[code]["price"],
        "quantity": quantity,
        "category": inventory[code]["category"]
    })

    print("Product added to cart successfully!")


# Calculate tiered discount
def calculate_discount(subtotal):

    if subtotal >= 5000:
        discount_rate = 0.20
    elif subtotal >= 3000:
        discount_rate = 0.15
    elif subtotal >= 1000:
        discount_rate = 0.10
    else:
        discount_rate = 0.00

    discount = subtotal * discount_rate

    return discount


# Calculate GST
def calculate_gst(amount):
    gst_rate = 0.18
    return amount * gst_rate


# Calculate bill
def generate_bill(cart):

    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    discount = calculate_discount(subtotal)

    taxable_amount = subtotal - discount

    gst = calculate_gst(taxable_amount)

    total = taxable_amount + gst

    return subtotal, discount, gst, total


# Display inventory
def display_inventory(inventory):

    print("\n========== STORE INVENTORY ==========")

    for code, details in inventory.items():
        print(
            code,
            "|", details["name"],
            "| Price: ₹", details["price"],
            "| Stock:", details["stock"],
            "| Category:", details["category"]
        )


# Display cart
def display_cart(cart):

    print("\n========== SHOPPING CART ==========")

    if not cart:
        print("Cart is empty.")
        return

    for item in cart:
        amount = item["price"] * item["quantity"]

        print(
            item["name"],
            "| Quantity:", item["quantity"],
            "| Amount: ₹{:.2f}".format(amount)
        )
