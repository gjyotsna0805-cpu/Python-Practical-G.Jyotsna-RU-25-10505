
# main.py

import billing_utils
import math
from datetime import datetime

# Nested dictionary inventory
inventory = {
    "P101": {
        "name": "Laptop",
        "price": 45000,
        "stock": 5,
        "category": "Electronics"
    },

    "P102": {
        "name": "Headphones",
        "price": 1500,
        "stock": 10,
        "category": "Electronics"
    },

    "P103": {
        "name": "Shoes",
        "price": 2000,
        "stock": 8,
        "category": "Fashion"
    },

    "P104": {
        "name": "T-Shirt",
        "price": 800,
        "stock": 15,
        "category": "Fashion"
    },

    "P105": {
        "name": "Watch",
        "price": 3000,
        "stock": 6,
        "category": "Accessories"
    }
}

# Shopping cart
cart = []

# Promotional categories
promo_categories = {"Electronics", "Fashion"}

# Main menu
while True:

    print("\n========== RETAIL INVENTORY & BILLING ==========")
    print("1. View Inventory")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice! Enter a number.")
        continue

    choice = int(choice)

    # View inventory
    if choice == 1:

        billing_utils.display_inventory(inventory)

    # Add product
    elif choice == 2:

        billing_utils.display_inventory(inventory)

        code = input("\nEnter product code: ").upper()
        quantity_input = input("Enter quantity: ")

        try:
            quantity = int(quantity_input)

            if not math.isfinite(quantity):
                print("Invalid quantity!")
                continue

            billing_utils.add_to_cart(
                inventory, cart, code, quantity
            )

        except ValueError:
            print("Please enter a valid quantity.")

    # View cart
    elif choice == 3:

        billing_utils.display_cart(cart)

        # Set operations
        purchased_categories = {
            item["category"] for item in cart
        }

        print("\nUnique Purchased Categories:")
        print(purchased_categories)

        print("Promotional Categories:")
        print(promo_categories)

        print(
            "Categories eligible for promotion:",
            purchased_categories.intersection(promo_categories)
        )

        print(
            "Other Purchased Categories:",
            purchased_categories.difference(promo_categories)
        )

    # Generate invoice
    elif choice == 4:

        if not cart:
            print("Your cart is empty!")
            continue

        subtotal, discount, gst, total = (
            billing_utils.generate_bill(cart)
        )

        # Timestamp
        current_time = datetime.now()

        print("\n======================================")
        print("           RETAIL STORE INVOICE")
        print("======================================")

        print("Date and Time:", current_time.strftime(
            "%d-%m-%Y %H:%M:%S"
        ))

        print("--------------------------------------")

        for item in cart:

            amount = item["price"] * item["quantity"]

            print(
                "{} x {} = ₹{:.2f}".format(
                    item["name"],
                    item["quantity"],
                    amount
                )
            )

        print("--------------------------------------")

        print("Subtotal       : ₹{:.2f}".format(subtotal))
        print("Discount       : ₹{:.2f}".format(discount))
        print("GST (18%)      : ₹{:.2f}".format(gst))
        print("--------------------------------------")
        print("Final Amount   : ₹{:.2f}".format(total))

        print("======================================")
        print("       THANK YOU FOR SHOPPING!")
        print("======================================")

        # Clear cart after successful billing
        cart.clear()

    # Exit
    elif choice == 5:

        print("Thank you! Visit Again.")
        break

    else:
        print("Invalid choice! Select between 1 and 5.")
