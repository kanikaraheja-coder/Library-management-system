from data import book

def show_book():

    print("\nAvailable Books\n")

    if not book:
        print("No Books Available")
        return

    for name, copies in book.items():
        print(f"{name} --> {copies}")