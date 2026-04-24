# Import books dictionary from utils
from utils import books

def add_book():
    n = int(input("How many books you want to add: "))

    # Loop to add multiple books
    for i in range(n):
        book_name = input(f"Enter book {i+1} name: ").strip().upper()

        # Add book in dictionary
        books[book_name] = None

    print("Book added successfully")