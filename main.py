from add_book import add_book
from issue_book import issue_book
from return_book import return_book
from show_book import show_book
from show_issued import show_issued

def menu():

    while True:

        print("""

1. Add Book
2. Show Books
3. Issue Book
4. Return Book
5. Show Issued Books
6. Exit
""")

        choice = input("Enter Choice : ")

        if choice == "1":
            add_book()

        elif choice == "2":
            show_book()

        elif choice == "3":
            issue_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            show_issued()

        elif choice == "6":
            print("Thank You 😊")
            break

        else:
            print("Invalid Choice")

if __name__ == "__main__":
    menu()