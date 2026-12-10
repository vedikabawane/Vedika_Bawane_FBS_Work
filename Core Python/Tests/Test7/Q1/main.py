
import book

while True:
    print("\n----- BOOK MANAGEMENT SYSTEM -----")
    print("1. Add Book")
    print("2. Delete Book")
    print("3. Display All Books")
    print("4. Search Book")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        book.add_book()

    elif ch == 2:
        book.delete_book()

    elif ch == 3:
        book.display_books()

    elif ch == 4:
        book.search_book()

    elif ch == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
