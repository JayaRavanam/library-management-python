from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully.")

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print(f"Book '{book.title}' removed.")
                return
        print("Book not found.")

    def search_books(self, keyword):
        results = [b for b in self.books if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower() or keyword.lower() in b.genre.lower()]
        return results

    def add_borrower(self, borrower):
        self.borrowers.append(borrower)
        print(f"Borrower '{borrower.name}' added successfully.")

    def get_borrower(self, membership_id):
        for b in self.borrowers:
            if b.membership_id == membership_id:
                return b
        return None

    def borrow_book(self, membership_id, isbn):
        borrower = self.get_borrower(membership_id)
        if not borrower:
            print("Borrower not found.")
            return

        for book in self.books:
            if book.isbn == isbn:
                if book.quantity > 0:
                    book.quantity -= 1
                    due_date = datetime.now() + timedelta(days=14)
                    borrower.borrowed_books.append((book, due_date))
                    print(f"'{book.title}' borrowed by {borrower.name}. Due date: {due_date.strftime('%Y-%m-%d')}")
                    return
                else:
                    print("Book not available.")
                    return
        print("Book not found.")

    def return_book(self, membership_id, isbn):
        borrower = self.get_borrower(membership_id)
        if not borrower:
            print("Borrower not found.")
            return

        for borrowed in borrower.borrowed_books:
            book, due_date = borrowed
            if book.isbn == isbn:
                borrower.borrowed_books.remove(borrowed)
                book.quantity += 1
                print(f"'{book.title}' returned by {borrower.name}.")
                return
        print("Book not found in borrower's record.")

    def list_overdue_books(self):
        today = datetime.now()
        print("\n--- Overdue Books ---")
        for borrower in self.borrowers:
            for book, due_date in borrower.borrowed_books:
                if due_date < today:
                    print(f"{book.title} borrowed by {borrower.name} (Due: {due_date.strftime('%Y-%m-%d')})")
