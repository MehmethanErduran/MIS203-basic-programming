class Product:
    def __init__(self, code, name, price, stock):
        self.code = code
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        """Decrease the stock and return True, or return False if the sale is not possible."""
        if quantity <= 0 or quantity > self.stock:
            return False
        self.stock -= quantity
        return True

    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity

    def __str__(self):
        return f"{self.code} {self.name}: {self.price:.2f} TRY, stock {self.stock}"


if __name__ == "__main__":
    test = Product("T-1", "Test item", 100.0, 5)
    assert test.sell(5) is True
    assert test.stock == 0
    assert test.sell(1) is False
    print("product.py tests passed")
