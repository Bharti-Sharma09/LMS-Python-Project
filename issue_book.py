from utils import books, issued_books

def issue_book():

    student = input("Enter Student name :").title()
    n = int(input("How many books do you want to issue: "))
    days = int(input("For how many days :"))
    issue_date = input("Enter issue date (DD/MM/YYYY): ")

    # split date into day, month, year
    day, month, year = issue_date.split("/")
    day = int(day)
    month = int(month)
    year = int(year)

    # Loop for issuing multiple books
    for i in range(n):
        book_name = input(f"Enter book {i+1} name: ").strip().upper()

        if book_name in books:
            # remove from available books
            books.pop(book_name)              

            # add to issued books with details
            issued_books[book_name] = {"student":student, "day":day, "month":month, "year":year, "days":days}

            print(f"{book_name} issued to {student} successfully")

        elif book_name in issued_books:
            print(f"{book_name} is already issued")

        else:
            print(f"{book_name} is not available in library")


    # Fine notice
    print("\nNOTICE:\n")
    print("Late fine will be applied as:")
    print("Week 1 → 10Rs./day")
    print("Week 2 → 20Rs./day")
    print("Week 3 → 30Rs./day ...")