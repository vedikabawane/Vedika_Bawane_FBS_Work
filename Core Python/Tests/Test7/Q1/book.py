# 1. Using Modules concept
# Create a class to store book details (bid, name, price and author).
# Write a menu driven program with following options:
# a. Add Book
# b. Delete book by id
# c. Display all books
# d. Search book by id
# Use dictionary to store all information.


class Book:
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author


books = {}

def add_book():
    bid = int(input("Enter Book ID: "))

    if bid in books:
        print("Book ID already exists!")
    else:
        name = input("Enter Book Name: ")
        price = float(input("Enter Book Price: "))
        author = input("Enter Author Name: ")

        b = Book(bid, name, price, author)

        books[bid] = b
        print("Book added successfully!")


def delete_book():
    bid = int(input("Enter Book ID to delete: "))

    if bid in books:
        del books[bid]
        print("Book deleted successfully!")
    else:
        print("Book not found!")


def display_books():
    if len(books) == 0:
        print("No books available!")
    else:
        for bid, b in books.items():
            print("\nBook ID:", b.bid)
            print("Book Name:", b.name)
            print("Book Price:", b.price)
            print("Book Author:", b.author)


def search_book():
    bid = int(input("Enter Book ID to search: "))

    if bid in books:
        b = books[bid]

        print("\nBook Found!")
        print("Book ID:", b.bid)
        print("Book Name:", b.name)
        print("Book Price:", b.price)
        print("Book Author:", b.author)
    else:
        print("Book not found!")
