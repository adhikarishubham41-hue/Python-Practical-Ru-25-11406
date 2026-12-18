# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 2 | Question: 2.1
"""Reusable billing calculations for the retail inventory program."""

def calculate_bill(cart, inventory, promo_categories):
    subtotal = 0.0
    categories = set()
    lines = []
    for code, quantity in cart:
        item = inventory[code]
        gross = item["price"] * quantity
        subtotal += gross
        categories.add(item["category"])
        lines.append((item["name"], quantity, item["price"], gross))
    discount_rate = 0.10 if subtotal >= 5000 else 0.05 if subtotal >= 2000 else 0.0
    promo_bonus = 0.02 if categories & promo_categories else 0.0
    discount = subtotal * min(discount_rate + promo_bonus, 0.15)
    taxable = subtotal - discount
    gst = taxable * 0.18
    return lines, subtotal, discount, gst, taxable + gst, categories
