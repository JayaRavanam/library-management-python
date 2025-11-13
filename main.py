from src.library import Library
from src.book import Book
from src.borrower import Borrower

def main():
    library = Library()

    while True:
        print("\n=== Library Management Menu ===")
        print("1. Add Book")
        print("2. Add Borrower")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. List Overdue Books")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            genre = input("Genre: ")
            quantity = int(input("Quantity: "))
            library.add_book(Book(title, author, isbn, genre, quantity))

        elif choice == '2':
            name = input("Name: ")
            contact = input("Contact: ")
            membership_id = input("Membership ID: ")
            library.add_borrower(Borrower(name, contact, membership_id))

        elif choice == '3':
            mid = input("Membership ID: ")
            isbn = input("Book ISBN: ")
            library.borrow_book(mid, isbn)

        elif choice == '4':
            mid = input("Membership ID: ")
            isbn = input("Book ISBN: ")
            library.return_book(mid, isbn)

        elif choice == '5':
            keyword = input("Enter search keyword (title/author/genre): ")
            results = library.search_books(keyword)
            for b in results:
                print(b)
            if not results:
                print("No books found.")

        elif choice == '6':
            library.list_overdue_books()

        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
