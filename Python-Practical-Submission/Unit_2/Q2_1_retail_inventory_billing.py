# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 2 | Question: 2.1
"""Retail inventory and billing system. Requires billing_utils.py in same folder."""

from datetime import datetime
import math
from billing_utils import calculate_bill

inventory = {
    "P101": {"name": "Notebook", "price": 80.0, "stock": 30, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 50.0, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 450.0, "stock": 15, "category": "Electronics"},
    "P104": {"name": "Headphones", "price": 1200.0, "stock": 10, "category": "Electronics"},
    "P105": {"name": "Water Bottle", "price": 250.0, "stock": 20, "category": "Lifestyle"},
}
PROMO_CATEGORIES = {"Electronics", "Lifestyle"}

def main():
    cart = []
    print("Available inventory:")
    for code, item in inventory.items():
        print(code, item["name"], f"₹{item['price']:.2f}", "stock:", item["stock"])
    while True:
        code = input("Product code (or DONE): ").strip().upper()
        if code == "DONE": break
        if code not in inventory:
            print("Unknown code."); continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0 or qty > inventory[code]["stock"]:
                print("Invalid quantity or insufficient stock."); continue
        except ValueError:
            print("Quantity must be an integer."); continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty

    if not cart:
        print("Cart is empty."); return
    lines, subtotal, discount, gst, total, categories = calculate_bill(cart, inventory, PROMO_CATEGORIES)
    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    for name, qty, price, amount in lines:
        print(f"{name:<18} {qty:>3} x ₹{price:>8.2f} = ₹{amount:>9.2f}")
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"Discount: -₹{discount:.2f}")
    print(f"GST (18%): ₹{gst:.2f}")
    print(f"Grand total: ₹{total:.2f}")
    print("Unique categories:", categories)
    print("Promotional categories matched:", categories & PROMO_CATEGORIES)
    print("Unmatched categories:", categories - PROMO_CATEGORIES)
    print("Rounded payable amount:", math.ceil(total))

if __name__ == "__main__":
    main()
