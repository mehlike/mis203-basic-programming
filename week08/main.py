from cafe import Order
from storage import load_menu, save_menu, append_order, load_orders, write_report

def show_menu(menu):
    print("\n ---CAMPUS CAFE MENU---")

    for item in menu.values():
        print(item)

def take_order(menu):
    customer = input("Customer name: ")
    if customer.strip() == "":
        print("Customer name cannot be empty.")
        return

    old_orders = load_orders()

    if len(old_orders) == 0:
        order_id = 1
    else:
        order_id = max(order[0] for order in old_orders) + 1

    order = Order(order_id, customer)

    while True:
        show_menu(menu)
        code = input("\nEnter product code (or 'done' to finish): ").upper()

        if code == "DONE":
            break
        if code not in menu:
            print("product not found")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("please enter a valid number ")
            continue

        if order.add(menu[code], quantity):
            print("Product added to order")
        else:
            print("not enough stock or invalid quantity")

    if len(order.lines) == 0:
        print("no products added. Order cancelled")
        return
    print("\n" + order.receipt())

    save_menu(menu)
    append_order(order)

    print("Order saved succesfully")

def show_history():
    orders = load_orders()
    print("\n---- ORDER HISTORY ----")

    if len(orders) == 0:
        print("there are no orders yet")
        return

    for order in orders:
        order_id, customer, items, total = order

        print(f"Order ID: {order_id}")
        print(f"Customer: {customer}")
        print(f"Products: {items}")
        print(f"Total: {total:.2f} TRY")
        print("-" * 20)

def create_report(menu):
    orders = load_orders()

    total_revenue = 0
    product_sales = {}
    category_sales = {
        "coffee": 0,
        "tea": 0,
        "food": 0
    }

    for order in orders:
        total_revenue += order[3]

        for code, quantity in order[2].items():
            product_sales[code] = product_sales.get(code, 0) + quantity

            if code in menu:
                category = menu[code].category
                category_sales[category] += quantity

    if len(orders) > 0:
        average_order = total_revenue / len(orders)
    else:
        average_order = 0

    lines = []

    lines.append("--- CAMPUS CAFE REPORT ---")
    lines.append(f"Total orders: {len(orders)}")
    lines.append(f"Total revenue: {total_revenue:.2f} TRY")
    lines.append(f"Average order value: {average_order:.2f} TRY")

    if len(product_sales) > 0:
        best_code = max(product_sales, key=product_sales.get)
        best_name = menu[best_code].name
        lines.append(f"Best selling product: {best_name} ")
    else:
        lines.append("Best selling product: no sales yet")

    lines.append("")
    lines.append("--- CATEGORY SALES ---")

    for category, quantity in category_sales.items():
        lines.append(f"{category}: {quantity}")

    lines.append("")
    lines.append("--- LOW STOCK PRODUCTS ---")
    low_stock_found = False

    for item in menu.values():
        if item.stock < 5:
            lines.append(f"{item.name}: {item.stock} left")
            low_stock_found = True

    if not low_stock_found:
        lines.append("There are no low stock products")

    write_report(lines)

    print("\n")

    for line in lines:
        print(line)

    print("\nReport saved to report.txt.")

def main():
    menu = load_menu()

    print("Menu item count: ", len(menu))
    print(menu)

    while True:
        print("\n====== CAMPUS CAFE ORDER DESK ========")
        print("1. Show menu")
        print("2. New order")
        print("3. Order history")
        print("4. Create report" )
        print("5. Quit ")

        choice = input("Choose an option: ")

        if choice == "1":
            show_menu(menu)
        elif choice == "2":
            take_order(menu)
        elif choice == "3":
            show_history()
        elif choice == "4":
            create_report(menu)
        elif choice == "5":
            save_menu(menu)
            print("goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()


