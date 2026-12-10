"""Week 9 project A (module): the Book class used by main.py."""


class Book:
    def __init__(self, isbn, title, author, copies):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.copies = copies          # copies on the shelf
        self.borrowed = 0             # copies given to students

    def borrow(self):
        if self.copies == 0:
            return False
        self.copies -= 1
        self.borrowed += 1
        return True

    def give_back(self):
        if self.borrowed == 0:
            return False
        self.copies += 1
        self.borrowed -= 1
        return True

    def __str__(self):
        return (f"{self.isbn} | {self.title:<22} | {self.author:<18} | "
                f"on shelf {self.copies} | borrowed {self.borrowed}")


if __name__ == "__main__":
    b = Book("111", "Test", "Someone", 1)
    assert b.borrow() and not b.borrow()
    assert b.give_back() and not b.give_back()
    print("book.py tests passed")
