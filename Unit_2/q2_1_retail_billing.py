# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System
import math
import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Basmati Rice 5kg", "price": 450.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Notebook Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P103": {"name": "Bluetooth Speaker", "price": 1999.0, "stock": 8, "category": "Electronics"},
    "P104": {"name": "Office Chair", "price": 3500.0, "stock": 5, "category": "Furniture"},
    "P105": {"name": "Olive Oil 1L", "price": 650.0, "stock": 15, "category": "Grocery"},
    "P106": {"name": "Gel Pen Box", "price": 90.0, "stock": 100, "category": "Stationery"},
}
PROMO_CATEGORIES = {"Grocery", "Stationery"}     # set of promotional categories
cart = []                                         # list of cart items


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<22}{'Category':<13}{'Price':>9}{'Stock':>7}")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<22}{d['category']:<13}{d['price']:>9.2f}{d['stock']:>7}")


def in_cart_qty(code):
    return sum(i["qty"] for i in cart if i["code"] == code)


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    available = inventory[code]["stock"] - in_cart_qty(code)
    try:
        qty = bu.validate_quantity(input("Quantity: "), available)
    except ValueError as err:
        print(f"  Error: {err}")
        return
    d = inventory[code]
    cart.append({"code": code, "name": d["name"], "price": d["price"],
                 "qty": qty, "category": d["category"]})
    print(f"  Added {qty} x {d['name']}")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    subtotal = sum(i["price"] * i["qty"] for i in cart)
    promo = sum(i["price"] * i["qty"] * 0.05 for i in cart if i["category"] in PROMO_CATEGORIES)
    rate = bu.tier_discount_rate(subtotal)
    tier = (subtotal - promo) * rate
    taxable = subtotal - promo - tier
    gst = bu.calculate_gst(taxable)
    grand = math.ceil(taxable + gst)

    summary = {"subtotal": subtotal, "promo": promo, "rate": rate, "tier": tier,
               "taxable": taxable, "gst": gst, "grand": grand}
    stamp = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print("\n" + bu.format_invoice(cart, summary, stamp))

    purchased = {i["category"] for i in cart}                 # set of unique categories
    print("Unique categories purchased :", sorted(purchased))
    print("Promotional matches         :", sorted(purchased & PROMO_CATEGORIES))
    print("Non-promotional categories  :", sorted(purchased - PROMO_CATEGORIES))
    print("Promo categories not bought :", sorted(PROMO_CATEGORIES - purchased))

    for i in cart:                                            # update stock
        inventory[i["code"]]["stock"] -= i["qty"]
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. View cart  4. Checkout  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            for i in cart:
                print(f"  {i['code']} {i['name']} x{i['qty']} = {i['price'] * i['qty']:.2f}")
            if not cart:
                print("  Cart is empty.")
        elif ch == "4":
            checkout()
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
