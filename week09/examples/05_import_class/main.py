from product import Product

# Other ways to import, for comparison:
#   import product                -> then write product.Product("P-101", ...)
#   from product import *         -> works, but hides where names come from; avoid it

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
