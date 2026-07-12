from data import book, issued_books

def fine(issue_days, return_days):

    if return_days <= issue_days:
        return 0

    return (return_days - issue_days) * 10


def return_book():

    name = input("Book Name : ").upper()

    if name not in issued_books:
        print("Book Not Issued")
        return

    student = issued_books[name]["student"]
    copies = issued_books[name]["copies"]
    issue_days = issued_books[name]["days"]

    return_days = int(input("Return After Days : "))

    amount = fine(issue_days, return_days)

    if amount > 0:
        print(f"Fine = ₹{amount}")

    book[name] = book.get(name, 0) + copies

    del issued_books[name]

    print(f"{student} Returned {name}")