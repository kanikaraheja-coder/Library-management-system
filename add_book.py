from data import book

def add_book():
    name = input("Enter Book Name : ").upper()
    copies = int(input("Enter Number of Copies : "))

    if name in book:
        book[name] += copies
    else:
        book[name] = copies

    print("Book Added Successfully")