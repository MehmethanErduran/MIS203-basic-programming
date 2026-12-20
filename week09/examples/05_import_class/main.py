from product import Product


notebook = Product("P-101", "Notebook", 75.0, 12)
pen = Product("P-102", "Pen", 12.5, 40)

print(notebook)
print(pen)

if notebook.sell(5):
    print("Sold 5 notebooks.")

if not pen.sell(100):
    print("Cannot sell 100 pens: not enough stock.")

pen.restock(20)
print(pen)



