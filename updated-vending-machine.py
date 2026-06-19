# ╔══════════════════════════════════════════╗
# ║        🥤 MEGA VEND PRO 3000 🍟         ║
# ╚══════════════════════════════════════════╝

from datetime import datetime

# ─── INVENTORY ────────────────────────────────────────────────────────────────

ITEMS = [
    # Drinks
    {'id': 101, 'name': 'Teh Tarik',       'emoji': '🧋', 'price': 3.50, 'stock': 10, 'category': 'Drinks'},
    {'id': 102, 'name': 'Kopi O',          'emoji': '☕', 'price': 4.00, 'stock': 8,  'category': 'Drinks'},
    {'id': 103, 'name': 'Mineral Water',   'emoji': '💧', 'price': 1.50, 'stock': 20, 'category': 'Drinks'},
    {'id': 104, 'name': 'Pepsi',           'emoji': '🥤', 'price': 2.80, 'stock': 12, 'category': 'Drinks'},
    {'id': 105, 'name': 'Ice Lemon Tea',   'emoji': '🍋', 'price': 2.50, 'stock': 6,  'category': 'Drinks'},
    {'id': 106, 'name': 'Milo Ais',        'emoji': '🍫', 'price': 3.00, 'stock': 14, 'category': 'Drinks'},
    {'id': 107, 'name': 'Coconut Water',   'emoji': '🥥', 'price': 4.50, 'stock': 5,  'category': 'Drinks'},
    # Snacks
    {'id': 201, 'name': 'Mister Potato',   'emoji': '🥔', 'price': 2.50, 'stock': 15, 'category': 'Snacks'},
    {'id': 202, 'name': 'Mamee Monster',   'emoji': '🍜', 'price': 1.00, 'stock': 20, 'category': 'Snacks'},
    {'id': 203, 'name': 'Chipsmore',       'emoji': '🍪', 'price': 3.00, 'stock': 10, 'category': 'Snacks'},
    {'id': 204, 'name': 'Kit Kat',         'emoji': '🍫', 'price': 3.50, 'stock': 8,  'category': 'Snacks'},
    {'id': 205, 'name': 'Twisties',        'emoji': '🌀', 'price': 2.00, 'stock': 0,  'category': 'Snacks'},
    # Sweets
    {'id': 301, 'name': 'Mentos',          'emoji': '🍬', 'price': 1.50, 'stock': 18, 'category': 'Sweets'},
    {'id': 302, 'name': 'Sugus',           'emoji': '🍡', 'price': 1.00, 'stock': 25, 'category': 'Sweets'},
    {'id': 303, 'name': 'Hacks',           'emoji': '🔵', 'price': 1.20, 'stock': 22, 'category': 'Sweets'},
]

VALID_NOTES   = [0.10, 0.20, 0.50, 1.00, 5.00, 10.00, 50.00]
MACHINE_NAME  = "MEGA VEND PRO 3000"
DIVIDER       = "=" * 52
THIN_DIV      = "-" * 52


# ─── DISPLAY HELPERS ──────────────────────────────────────────────────────────

def clear_section():
    print()

def header():
    print(DIVIDER)
    print(f"  🎰  {MACHINE_NAME}  🎰".center(52))
    print(DIVIDER)

def show_menu():
    header()
    categories = {}
    for item in ITEMS:
        categories.setdefault(item['category'], []).append(item)

    for cat, cat_items in categories.items():
        print(f"\n  📂 {cat.upper()}")
        print(f"  {'ID':<6} {'Item':<18} {'Price':>8}   {'Stock':>5}")
        print(f"  {THIN_DIV[:-4]}")
        for item in cat_items:
            stock_display = f"{item['stock']:>3}" if item['stock'] > 0 else " OUT"
            flag = " ⚠️ " if item['stock'] <= 3 and item['stock'] > 0 else "    "
            print(f"  {item['id']:<6} {item['emoji']} {item['name']:<16} RM{item['price']:>5.2f}{flag}{stock_display}")

    print(f"\n  {'0':<6} {'🚪 Checkout & Pay / Quit':<30}")
    print(DIVIDER)


def show_cart(cart):
    if not cart:
        print("\n  🛒 Your cart is empty.")
        return
    print(f"\n  {'─'*46}")
    print(f"  🛒  YOUR CART")
    print(f"  {'─'*46}")
    print(f"  {'Item':<22} {'Qty':>4} {'Price':>8} {'Total':>8}")
    print(f"  {'─'*46}")
    for item_id, qty in cart.items():
        item = get_item(item_id)
        subtotal = item['price'] * qty
        print(f"  {item['emoji']} {item['name']:<20} x{qty:>2}  RM{item['price']:>5.2f} RM{subtotal:>6.2f}")
    print(f"  {'─'*46}")
    print(f"  {'TOTAL':>42} RM{cart_total(cart):>6.2f}")
    print(f"  {'─'*46}")


def print_receipt(cart, paid, change):
    now = datetime.now().strftime("%d/%m/%Y  %H:%M:%S")
    print(f"\n  {'═'*46}")
    print(f"  🧾  RECEIPT — {MACHINE_NAME}")
    print(f"  📅 {now}")
    print(f"  {'─'*46}")
    for item_id, qty in cart.items():
        item = get_item(item_id)
        subtotal = item['price'] * qty
        print(f"  {item['emoji']} {item['name']:<22} x{qty} = RM{subtotal:.2f}")
    print(f"  {'─'*46}")
    print(f"  {'Total Paid:':>30} RM{paid:.2f}")
    print(f"  {'Change:':>30} RM{change:.2f}")
    print(f"  {'─'*46}")
    print(f"  ✨ Thank you! Come again! ✨".center(48))
    print(f"  {'═'*46}\n")


# ─── LOGIC HELPERS ────────────────────────────────────────────────────────────

def get_item(item_id):
    return next((i for i in ITEMS if i['id'] == item_id), None)

def cart_total(cart):
    return sum(get_item(iid)['price'] * qty for iid, qty in cart.items())

def prompt_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return -99  # sentinel for bad input

def prompt_float(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        return -99.0


# ─── CART MANAGEMENT ──────────────────────────────────────────────────────────

def add_to_cart(cart, item_id):
    item = get_item(item_id)

    if item is None:
        print("  ❌ Invalid Item ID. Try again.")
        return

    if item['stock'] <= 0:
        print(f"  😔 Sorry, {item['name']} is OUT OF STOCK.")
        return

    # Check cart doesn't exceed stock
    already_in_cart = cart.get(item_id, 0)
    if already_in_cart >= item['stock']:
        print(f"  ⚠️  Only {item['stock']} unit(s) available — can't add more.")
        return

    cart[item_id] = already_in_cart + 1
    print(f"  ✅ Added {item['emoji']} {item['name']} to cart! (x{cart[item_id]})")


# ─── PAYMENT ──────────────────────────────────────────────────────────────────

def payment(cart):
    total = cart_total(cart)
    inserted = 0.0

    print(f"\n  💳 TIME TO PAY")
    print(f"  Accepted: RM {' | RM '.join(str(n) for n in VALID_NOTES)}")
    print(THIN_DIV)

    while inserted < total:
        remaining = total - inserted
        print(f"  💰 Amount Due: RM{remaining:.2f}  (Paid: RM{inserted:.2f})")

        raw = prompt_float("  Insert cash >> RM ")
        if raw == -99.0:
            print("  ❌ Invalid input. Enter a number (e.g. 1.00)")
            continue
        if raw == -1:
            print("  🚫 Transaction cancelled. Returning items to shelf.")
            return False
        if raw not in VALID_NOTES:
            print(f"  ❌ RM{raw:.2f} is not accepted. Use valid notes/coins.")
            continue
        inserted += raw
        print(f"  ✔️  RM{raw:.2f} received.")

    change = inserted - total

    # Dispense items
    for item_id, qty in cart.items():
        get_item(item_id)['stock'] -= qty

    print_receipt(cart, inserted, change)
    return True


# ─── MAIN LOOP ────────────────────────────────────────────────────────────────

def main():
    cart = {}
    print(f"\n  🎉 Welcome to {MACHINE_NAME}! 🎉")
    print("  Add items by entering their ID. Enter 0 to pay.")

    while True:
        clear_section()
        show_menu()
        show_cart(cart)
        clear_section()

        choice = prompt_int("  👉 Enter Item ID (or 0 to checkout) >> ")

        if choice == -99:
            print("  ❌ Please enter a valid number.")
            input("  Press Enter to continue...")
            continue

        if choice == 0:
            if not cart:
                confirm = input("  🛒 Cart is empty. Quit? (y/n) >> ").strip().lower()
                if confirm == 'y':
                    print("\n  👋 Goodbye! Have a great day!\n")
                    break
            else:
                show_cart(cart)
                confirm = input("  ✅ Proceed to payment? (y/n) >> ").strip().lower()
                if confirm == 'y':
                    success = payment(cart)
                    if success:
                        cart = {}  # clear cart after successful payment
                        input("  Press Enter to continue shopping...")
        else:
            add_to_cart(cart, choice)
            input("  Press Enter to continue...")


if __name__ == "__main__":
    main()