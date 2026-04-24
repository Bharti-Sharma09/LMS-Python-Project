from utils import books, issued_books

# Function to convert date into total days
def total_days(day, month, year):
    return day + (month * 30) + (year * 365)


# Function to calculate fine
def calculate_fine(extra_days):
    fine = 0

    # Loop through each extra day
    for day in range(1, extra_days + 1):
        week = (day - 1) // 7 + 1                # check which week the day falls into
        fine += 10 * week                        # fine increases week wise

    return fine


def return_book():

    student_name = input("Enter student name :").title()
    n = int(input("How many books you want to return: "))

    return_date = input("Enter return date (DD/MM/YYYY): ")

    # Split and convert return date into integers
    r_day, r_month, r_year = map(int, return_date.split("/"))

    for i in range(n):
        book_name = input(f"Enter book {i+1} name: ").upper()

        if book_name in issued_books:
            data = issued_books[book_name]

            # check if the book belong to this student or not
            if data["student"] != student_name:
                print(f"{book_name} is not issued to {student_name}")
                continue

            # Get issue date from stored data
            i_day = data["day"]
            i_month = data["month"]
            i_year = data["year"]
            allowed_days = data["days"]

            # Convert both dates into total days
            issue_total = total_days(i_day, i_month, i_year)
            return_total = total_days(r_day, r_month, r_year)

            # Calculate extra days
            used_days = return_total - issue_total
            extra_days = used_days - allowed_days

            # Fine calculation
            if extra_days > 0:
                fine = calculate_fine(extra_days)
            else:
                fine = 0

            # Removed from issued book and back to available books
            issued_books.pop(book_name)
            books[book_name] = None

            # Output
            print(f"\nBook: {book_name}")
            print(f"Student: {data['student']}")
            print(f"Allowed Days: {allowed_days}")
            print(f"Used Days: {used_days}")

            if fine > 0:
                print(f"Fine: {fine} Rs.")
            else:
                print("Returned on time (No fine)")

        else:
            print(f"{book_name} is not in issued records")