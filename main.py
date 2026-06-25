from managers.library import Library

library = Library()

while True:

    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")

    choice = input("Choose: ")

    match choice:

        case "1":
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")

            try:
                quantity = int(input("Quantity: "))
                library.add_book(book_id, title, author, quantity)
            except ValueError:
                print("Quantity must be number!")

        case "2":
            library.show_books()

        case "3":
            book = library.find_book(input("Book ID: "))
            if book:
                book.show_info()
            else:
                print("Book not found!")

        case "4":
            library.delete_book(input("Book ID: "))

        case "5":
            student_id = input("Student ID: ")
            name = input("Name: ")
            class_name = input("Class: ")

            library.add_student(student_id, name, class_name)

        case "6":
            library.show_students()

        case "7":
            student = library.find_student(input("Student ID: "))
            if student:
                student.show_info()
            else:
                print("Student not found!")

        case "8":
            library.delete_student(input("Student ID: "))

        case "9":
            student_id = input("Student ID: ")
            book_id = input("Book ID: ")

            library.borrow_book(student_id, book_id)

        case "10":
            book_id = input("Book ID: ")
            library.return_book(book_id)

        case "0":
            print("Good Bye!")
            break

        case _:
            print("Invalid choice!")