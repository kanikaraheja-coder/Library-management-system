from data import issued_books

def show_issued():

    if not issued_books:
        print("No Books Issued")
        return

    for book, detail in issued_books.items():
        print(f"""
Book : {book}
Student : {detail['student']}
Copies : {detail['copies']}
Days : {detail['days']}
""")