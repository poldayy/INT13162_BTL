class Book:

    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def borrow(self):
        if self.__quantity > 0:
            self.__quantity -= 1
            return True
        return False

    def return_book(self):
        self.__quantity += 1

    def show_info(self):
        print(
            f"{self.id:<10}"
            f"{self.title:<25}"
            f"{self.author:<25}"
            f"{self.quantity}"
        )