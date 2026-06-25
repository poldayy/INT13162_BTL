from models.book import Book
from models.student import Student


class Library:

    def __init__(self):
        self.books = []
        self.students = []

    # ================= BOOK =================

    def add_book(self, book_id, title, author, quantity):
        book = Book(book_id, title, author, quantity)
        self.books.append(book)

    def show_books(self):
        if not self.books:
            print("Chưa có sách!")
            return

        print("-" * 70)
        print(
            f"{'Mã':<10}"
            f"{'Tên sách':<25}"
            f"{'Tác giả':<25}"
            f"{'SL'}"
        )
        print("-" * 70)

        for book in self.books:
            book.show_info()

    def find_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.find_book(book_id)

        if book is None:
            print("Book not found!")
            return

        self.books.remove(book)
        print("Xóa sách thành công!")

    # ================= STUDENT =================

    def add_student(self, student_id, name, class_name):
        student = Student(student_id, name, class_name)
        self.students.append(student)

    def show_students(self):
        if not self.students:
            print("Chưa có sinh viên!")
            return

        print("-" * 60)
        print(
            f"{'Mã':<10}"
            f"{'Họ tên':<25}"
            f"{'Lớp'}"
        )
        print("-" * 60)

        for student in self.students:
            student.show_info()

    def find_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        self.students.remove(student)
        print("Xóa sinh viên thành công!")

    # ================= BORROW =================

    def borrow_book(self, student_id, book_id):

        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        book = self.find_book(book_id)

        if book is None:
            print("Book not found!")
            return

        if book.borrow():
            print(f"{student.name} mượn sách thành công!")
        else:
            print("Sách đã hết!")

    # ================= RETURN =================

    def return_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            print("Book not found!")
            return

        book.return_book()

        print("Trả sách thành công!")