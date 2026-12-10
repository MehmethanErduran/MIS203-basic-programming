"""Week 9 example 4: keep many objects in a list and print them nicely with __str__."""


class Product:
    def __init__(self, code, name, price, stock):
        self.code = code
        self.name = name
        self.price = price
        self.stock = stock

    def stock_value(self):
        return self.price * self.stock

    def __str__(self):                  # print(product) uses this text
        return f"{self.code} | {self.name:<10} | {self.price:>7.2f} TRY | stock {self.stock}"


products = [
    Product("P-101", "Notebook", 75.0, 12),
    Product("P-102", "Pen", 12.5, 40),
    Product("P-103", "Backpack", 450.0, 3),
]

for product in products:
    print(product)

total = sum(product.stock_value() for product in products)
print(f"Total stock value: {total:.2f} TRY")

low = [product.name for product in products if product.stock < 5]
print("Low stock:", low)
