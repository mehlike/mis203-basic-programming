class Inventory:

    def __init__(self):
        self.products = {
            "P001": {"name": "Notebook", "price": 50, "stock": 20},
            "P002": {"name": "Pen", "price": 10, "stock": 30},
            "P003": {"name": "Pencil", "price": 5, "stock": 25}
        }

    def show_stock(self):
        print("\n--- Stock List ---")

        for code in self.products:
            print("Product code:", code)
            print("Name:", self.products[code]["name"])
            print("Price:", self.products[code]["price"])
            print("Stock:", self.products[code]["stock"])
            print()

    def sell_product(self):
        code = input("Product code: ")
        amount = int(input("Quantity: "))

        if code in self.products:
            if amount <= self.products[code]["stock"]:
                self.products[code]["stock"] -= amount
                print("Product sold.")
            else:
                print("Not enough stock.")
        else:
            print("Product not found.")

    def restock_product(self):
        code = input("Product code: ")
        amount = int(input("Quantity: "))

        if code in self.products:
            self.products[code]["stock"] += amount
            print("Stock updated.")
        else:
            print("Product not found.")

    def report(self):
        total = 0

        print("\n--- Inventory Report ---")

        for code in self.products:
            price = self.products[code]["price"]
            stock = self.products[code]["stock"]

            total = total + (price * stock)

        print("Total inventory value:", total)


inventory = Inventory()

while True:
    print("\n--- Inventory Desk ---")
    print("1. Show stock")
    print("2. Sell product")
    print("3. Restock product")
    print("4. Report")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        inventory.show_stock()

    elif choice == "2":
        inventory.sell_product()

    elif choice == "3":
        inventory.restock_product()

    elif choice == "4":
        inventory.report()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Wrong choice.")
