categories = ("coffee", "tea", "food")

class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price= price
        self.stock = stock

    def can_sell(self,quantity):
        if quantity >= 1 and quantity <= self.stock:
            return True
        else:
            return False

    def sell(self,quantity):
        if self.can_sell(quantity):
            self.stock = self.stock - quantity
            return True
        else:
            return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code}  {self.name:<14} {self.category:<8} {self.price:>6.2f} TRY  stock: {self.stock}"

class Order:

    def __init__(self,order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = item.price * quantity 

            self.lines.append((item.code, item.name, quantity, line_total))

            return True
        else:
            return False

    def subtotal(self):
        result = 0

        for line in self.lines:
            result = result + line[3]

        return result

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        else:
            return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        order_items = []

        for line in self.lines:
            order_items.append(line[0] + ":" + str(line[2]))

        item_text = ",".join(order_items)

        return f"{self.order_id}|{self.customer}|{item_text}|{self.total():.2f}"

    def receipt(self):
        result = f"--- Order {self.order_id}: {self.customer} ---\n"

        for line in self.lines:
            result += f"{line[2]} x {line[1]:<14} {line[3]:.2f} TRY\n"

        result += f"SUBTOTAL: {self.subtotal():.2f} TRY\n"
        result += f"DİSCOUNT: {self.discount():.2f} TRY\n"
        result += f"TOTAL: {self.total():.2f} TRY"

        return result


