from pathlib import Path
from cafe import MenuItem, categories

DATA = Path(__file__).resolve().parent / "data"

MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"

def load_menu():
    menu = {}

    with open(MENU_FILE, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            parts = line.strip().split("|")

            if len(parts) != 5:
                print(f"Skipped line {number}: {line.strip()}")
                continue 

            code, name, category, price, stock = parts 

            try:
                price = float(price)
                stock = int(stock)
            except ValueError:
                print(f"Skipped line {number}: {line.strip()}")
                continue

            code = code.upper()

            if category not in categories:
                print(f"Skipped line {number}: {line.strip()}")
                continue 

            item = MenuItem(code, name, category, price, stock)
            menu[code] = item
    return menu

def save_menu(menu):
    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")

def append_order(order):
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")

def load_orders():
    orders = []

    if not ORDERS_FILE.exists():
        return orders
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) != 4:
                continue

            try:
                order_id = int(parts[0])
                customer = parts[1]
                total = float(parts[3])

                items = {}

                if parts[2]:
                    for product in parts[2].split(","):
                        code, quantity = product.split(":")
                        items[code.upper()] = int(quantity)

                orders.append((order_id, customer, items, total))

            except ValueError:
                continue

    return orders

def write_report(lines):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
