from data import book, issued_books

def issue_book():

    student = input("Student Name : ").upper()

    name = input("Book Name : ").upper()

    copies = int(input("Copies : "))

    days = int(input("Issue Days : "))

    if name not in book:
        print("Book Not Available")
        return

    if copies > book[name]:
        print(f"Only {book[name]} Copies Left")
        return

    book[name] -= copies

    if book[name] == 0:
        del book[name]

    issued_books[name] = {
        "student": student,
        "copies": copies,
        "days": days
    }

    print("Book Issued Successfully")