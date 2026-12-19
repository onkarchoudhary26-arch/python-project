#Modular Retail Inventory & Billing System
#Lists, Sets, Dictionaries & Custom Modules

import math
from datetime import datetime

# Functions
def calculate_total(cart):
    total = 0
    for item in cart:
        total += item["price"] * item["qty"]
    return total

def calculate_discount(total):
    if total >= 5000:
        return total * 0.20
    elif total >= 2000:
        return total * 0.10
    elif total >= 1000:
        return total * 0.05
    return 0

def calculate_gst(amount):
    return amount * 0.18


# Inventory
inventory = {
    101: {"name": "Laptop", "price": 45000, "stock": 5, "category": "Electronics"},
    102: {"name": "Mouse", "price": 500, "stock": 20, "category": "Electronics"},
    103: {"name": "Shirt", "price": 1200, "stock": 10, "category": "Clothing"},
    104: {"name": "Rice", "price": 800, "stock": 15, "category": "Grocery"}
}

cart = []
categories = set()
promo = {"Electronics", "Clothing"}

while True:
    print("\n===== STORE INVENTORY =====")

    for code, item in inventory.items():
        print(code, item["name"], "Rs.", item["price"],
              "Stock:", item["stock"])

    print("0. Generate Bill")

    try:
        code = int(input("Enter product code: "))

        if code == 0:
            break

        if code not in inventory:
            print("Invalid product!")
            continue

        qty = int(input("Enter quantity: "))

        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Invalid quantity!")
            continue

        item = inventory[code]

        cart.append({
            "name": item["name"],
            "price": item["price"],
            "qty": qty
        })

        categories.add(item["category"])
        item["stock"] -= qty

        print("Item Added!")

    except ValueError:
        print("Please enter a valid number!")


# Generate Invoice
if cart:
    total = calculate_total(cart)
    discount = calculate_discount(total)
    amount = total - discount
    gst = calculate_gst(amount)
    final = math.ceil(amount + gst)

    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    for item in cart:
        print(item["name"], "x", item["qty"],
              "= Rs.", item["price"] * item["qty"])

    print("-----------------------------")
    print("Subtotal: Rs.", total)
    print("Discount: Rs.", discount)
    print("GST (18%): Rs.", gst)
    print("Final Amount: Rs.", final)
    print("Purchased Categories:", categories)
    print("Promotional Categories:", categories & promo)

    print("=============================")
    print("Thank You For Shopping!")

else:
    print("Cart is Empty!")
