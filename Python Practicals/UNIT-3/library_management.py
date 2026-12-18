
# OOP Library Management Capstone
from datetime import datetime, timedelta


# Custom Exceptions
class BookUnavailableError(Exception):
    pass


class BorrowingLimitError(Exception):
    pass


# Class 1: Book
class Book:

    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN! ISBN must contain 10 or 13 digits.")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    # Static method to validate ISBN
    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

    # Display book information
    def display_info(self):
        status = "Available" if self.available else "Issued"

        print("ISBN:", self.isbn)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Status:", status)


# Class 2: Member
class Member:

    BORROWING_LIMIT = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

        # Composition: Member maintains borrowed book records
        self.borrowed_books = {}
        self.fine_balance = 0

    # Borrow book
    def borrow_book(self, book, due_date):

        if len(self.borrowed_books) >= Member.BORROWING_LIMIT:
            raise BorrowingLimitError(
                "Borrowing limit reached! Maximum 3 books allowed."
            )

        if not book.available:
            raise BookUnavailableError("This book is already issued.")

        book.available = False
        self.borrowed_books[book.isbn] = {
            "book": book,
            "due_date": due_date
        }

    # Display member information
    def display_info(self):
        print("\nMember ID:", self.member_id)
        print("Member Name:", self.name)
        print("Borrowed Books:", len(self.borrowed_books))
        print("Fine Balance: Rs.", self.fine_balance)


# Class 3: Library
class Library:

    # Class variable
    default_loan_days = 14

    def __init__(self, name):
        self.name = name

        # Composition: Library manages books and members
        self.catalog = {}
        self.members = {}

        self.transaction_log = []

    # Class method to update loan days
    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")

        cls.default_loan_days = days

    # Add book
    def add_book(self, book):

        if book.isbn in self.catalog:
            print("Book already exists!")
            return

        self.catalog[book.isbn] = book
        print("Book added successfully!")

    # Register member
    def add_member(self, member):

        if member.member_id in self.members:
            print("Member already registered!")
            return

        self.members[member.member_id] = member
        print("Member registered successfully!")

    # Search book by title or author
    def search_book(self, keyword):

        found = False

        print("\n========== SEARCH RESULTS ==========")

        for book in self.catalog.values():

            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):

                book.display_info()
                print("-----------------------")
                found = True

        if not found:
            print("No matching books found.")

    # Issue book
    def issue_book(self, isbn, member_id):

        if isbn not in self.catalog:
            raise ValueError("Book not found in library.")

        if member_id not in self.members:
            raise ValueError("Member not found.")

        book = self.catalog[isbn]
        member = self.members[member_id]

        due_date = (
            datetime.now() +
            timedelta(days=Library.default_loan_days)
        )

        member.borrow_book(book, due_date)

        self.transaction_log.append(
            "{} | ISSUED | {} | {}".format(
                datetime.now(), book.title, member.name
            )
        )

        print("Book issued successfully!")
        print("Due Date:", due_date.strftime("%d-%m-%Y"))

    # Return book
    def return_book(self, isbn, member_id):

        if member_id not in self.members:
            raise ValueError("Member not found.")

        member = self.members[member_id]

        if isbn not in member.borrowed_books:
            raise ValueError("This member has not borrowed this book.")

        record = member.borrowed_books[isbn]
        book = record["book"]
        due_date = record["due_date"]

        return_date = datetime.now()

        # Calculate late fine
        fine = 0

        if return_date > due_date:
            late_days = (return_date - due_date).days

            if return_date.time() > due_date.time():
                late_days += 1

            fine = late_days * 5

        member.fine_balance += fine

        book.available = True

        del member.borrowed_books[isbn]

        self.transaction_log.append(
            "{} | RETURNED | {} | {} | Fine: Rs. {}".format(
                return_date, book.title, member.name, fine
            )
        )

        print("Book returned successfully!")
        print("Late Fine: Rs.", fine)
        print("Total Fine Balance: Rs.", member.fine_balance)

    # Display all books
    def display_books(self):

        print("\n========== LIBRARY CATALOG ==========")

        if not self.catalog:
            print("No books available.")
            return

        for book in self.catalog.values():
            book.display_info()
            print("-----------------------")

    # Display transaction history
    def display_transactions(self):

        print("\n========== TRANSACTION LOG ==========")

        if not self.transaction_log:
            print("No transactions recorded.")
            return

        for transaction in self.transaction_log:
            print(transaction)


# Main Driver Program

library = Library("Central Public Library")

while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Display All Books")
    print("4. Search Book")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. View Member Details")
    print("8. View Transaction Log")
    print("9. Change Loan Period")
    print("10. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            isbn = input("Enter ISBN (10 or 13 digits): ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(isbn, title, author)
            library.add_book(book)

        elif choice == "2":

            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")

            member = Member(member_id, name)
            library.add_member(member)

        elif choice == "3":

            library.display_books()

        elif choice == "4":

            keyword = input("Enter title or author to search: ")
            library.search_book(keyword)

        elif choice == "5":

            isbn = input("Enter ISBN: ")
            member_id = input("Enter Member ID: ")

            library.issue_book(isbn, member_id)

        elif choice == "6":

            isbn = input("Enter ISBN: ")
            member_id = input("Enter Member ID: ")

            library.return_book(isbn, member_id)

        elif choice == "7":

            member_id = input("Enter Member ID: ")

            if member_id in library.members:
                library.members[member_id].display_info()
            else:
                print("Member not found!")

        elif choice == "8":

            library.display_transactions()

        elif choice == "9":

            days = int(input("Enter new loan period in days: "))

            Library.set_loan_days(days)

            print("Loan period updated successfully!")

        elif choice == "10":

            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice! Select between 1 and 10.")

    except (ValueError, BookUnavailableError,
            BorrowingLimitError) as e:

        print("Error:", e)

    except Exception as e:

        print("Unexpected Error:", e)
