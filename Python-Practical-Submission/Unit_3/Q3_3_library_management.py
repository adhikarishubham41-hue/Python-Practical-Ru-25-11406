# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 3 | Question: 3.3
"""Console library system using composition and interacting classes."""

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not self.valid_isbn(isbn): raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn, self.title, self.author, self.available = isbn, title, author, True

    @staticmethod
    def valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog, self.members, self.transactions = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book): self.catalog[book.isbn] = book
    def add_member(self, member): self.members[member.member_id] = member

    def search(self, query):
        query = query.lower()
        return [b for b in self.catalog.values() if query in b.title.lower() or query in b.author.lower()]

    def issue(self, member_id, isbn):
        member, book = self.members[member_id], self.catalog[isbn]
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit (3 books) reached.")
        book.available = False
        member.borrowed[isbn] = date.today()
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")

    def return_book(self, member_id, isbn, returned_on=None):
        member, book = self.members[member_id], self.catalog[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed that book.")
        returned_on = returned_on or date.today()
        days = (returned_on - member.borrowed.pop(isbn)).days
        fine = max(0, days - self.default_loan_days) * 5
        member.fine_balance += fine
        book.available = True
        self.transactions.append(f"{returned_on}: {member.name} returned {book.title}; fine ₹{fine:.2f}")
        return fine

def main():
    library = Library()
    library.add_book(Book("9780131103627", "The C Programming Language", "Kernighan"))
    library.add_book(Book("9780132350884", "Clean Code", "Robert Martin"))
    library.add_book(Book("9781492056355", "Fluent Python", "Luciano Ramalho"))
    library.add_member(Member("M01", "Anaya"))
    library.add_member(Member("M02", "Kabir"))
    while True:
        print("\n1 Search 2 Issue 3 Return 4 Transactions 5 Member fine 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                for b in library.search(input("Title/author: ")):
                    print(b.isbn, b.title, "-", b.author, "|", "Available" if b.available else "Issued")
            elif choice == "2": library.issue(input("Member ID: "), input("ISBN: ")); print("Issued.")
            elif choice == "3":
                fine = library.return_book(input("Member ID: "), input("ISBN: "))
                print(f"Returned. Fine: ₹{fine:.2f}")
            elif choice == "4": print(*library.transactions, sep="\n")
            elif choice == "5":
                member = library.members[input("Member ID: ")]
                print("Fine balance:", member.fine_balance)
            else: print("Invalid choice.")
        except (ValueError, KeyError) as exc: print("Error:", exc)

if __name__ == "__main__":
    main()
