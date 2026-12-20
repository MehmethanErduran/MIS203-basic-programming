def calculate_total(quantity_text, price_text):
    quantity = int(quantity_text)
    price = float(price_text)
    if quantity <= 0 or price < 0:
        raise ValueError("Quantity must be positive and price nonnegative")
    return quantity * price

if __name__ == "__main__":
    assert calculate_total("2", "75") == 150
    print("Core rule checked. Add it to a Tkinter button callback.")
