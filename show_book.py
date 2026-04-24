from utils import books

def show_book():
    print("\nAVAILABLE BOOKS\n")

    if len(books) == 0:
        print("No books are available in library")
    else:
        for book in books:
            print(f"{book}")