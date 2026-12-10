"""Week 9 project A: a small library desk. The Book class lives in book.py.

Run from this folder:  python3 main.py
"""
from book import Book

books = {
    "978-1": Book("978-1", "Python Crash Course", "Eric Matthes", 2),
    "978-2": Book("978-2", "Clean Code", "Robert C. Martin", 1),
    "978-3": Book("978-3", "Automate the Boring", "Al Sweigart", 3),
}


def find_book():
    isbn = input("ISBN: ").strip()
    book = books.get(isbn)
    if book is None:
        print("No book with this ISBN.")
    return book


def show_books():
    for book in books.values():
        print(book)


def main():
    while True:
        command = input("\n[list / borrow / return / quit]: ").strip().lower()
        if command == "list":
            show_books()
        elif command == "borrow":
            book = find_book()
            if book and book.borrow():
                print(f"Borrowed: {book.title}")
            elif book:
                print("No copies left on the shelf.")
        elif command == "return":
            book = find_book()
            if book and book.give_back():
                print(f"Returned: {book.title}")
            elif book:
                print("This book has no borrowed copies.")
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


main()
