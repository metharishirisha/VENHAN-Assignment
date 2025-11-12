# src/library.py
from datetime import datetime, timedelta
from typing import List, Optional, Tuple
from .book import Book
from .borrower import Borrower, BorrowRecord

class Library:
    def __init__(self, loan_days: int = 14):
        self.books: List[Book] = []
        self.borrowers: List[Borrower] = []
        self.loan_days = loan_days

    # Book operations
    def add_book(self, title: str, author: str, isbn: str, genre: str, quantity: int = 1) -> Book:
        existing = self.find_book_by_isbn(isbn)
        if existing:
            existing.update_quantity(existing.quantity + quantity)
            return existing
        book = Book(title=title, author=author, isbn=isbn, genre=genre, quantity=quantity)
        self.books.append(book)
        return book

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def search_books(self, title: str = None, author: str = None, genre: str = None) -> List[Book]:
        results = self.books
        if title:
            results = [b for b in results if title.lower() in b.title.lower()]
        if author:
            results = [b for b in results if author.lower() in b.author.lower()]
        if genre:
            results = [b for b in results if genre.lower() in b.genre.lower()]
        return results

    def update_book(self, isbn: str, **kwargs) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b: return False
        if 'title' in kwargs: b.title = kwargs['title']
        if 'author' in kwargs: b.author = kwargs['author']
        if 'genre' in kwargs: b.genre = kwargs['genre']
        if 'quantity' in kwargs: b.update_quantity(kwargs['quantity'])
        return True

    def remove_book(self, isbn: str) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b: return False
        self.books.remove(b)
        return True

    # Borrower operations
    def add_borrower(self, name: str, contact: str) -> Borrower:
        br = Borrower(name=name, contact=contact)
        self.borrowers.append(br)
        return br

    def find_borrower_by_membership(self, membership_id: str) -> Optional[Borrower]:
        return next((br for br in self.borrowers if br.membership_id == membership_id), None)

    def update_borrower_contact(self, membership_id: str, new_contact: str) -> bool:
        br = self.find_borrower_by_membership(membership_id)
        if not br: return False
        br.contact = new_contact
        return True

    # Borrow/return
    def borrow_book(self, membership_id: str, isbn: str) -> Tuple[bool, str]:
        br = self.find_borrower_by_membership(membership_id)
        if not br:
            return False, f"Borrower with ID {membership_id} not found."
        bk = self.find_book_by_isbn(isbn)
        if not bk:
            return False, f"Book with ISBN {isbn} not found."
        if not bk.is_available():
            return False, f"'{bk.title}' is not available."
        bk.quantity -= 1
        due = datetime.now() + timedelta(days=self.loan_days)
        br.borrow(book_isbn=isbn, due_date=due)
        return True, f"Borrowed. Due on {due.date()}"

    def return_book(self, membership_id: str, isbn: str) -> Tuple[bool, str]:
        br = self.find_borrower_by_membership(membership_id)
        if not br:
            return False, f"Borrower with ID {membership_id} not found."
        bk = self.find_book_by_isbn(isbn)
        if not bk:
            return False, f"Book with ISBN {isbn} not found."
        ok = br.return_book(isbn)
        if not ok:
            return False, "This borrower doesn't have this book recorded."
        bk.quantity += 1
        return True, "Book returned."

    # Reporting
    def list_overdue(self) -> List[Tuple[Borrower, BorrowRecord]]:
        now = datetime.now()
        overdue = []
        for br in self.borrowers:
            for rec in br.borrowed:
                if rec.is_overdue(now):
                    overdue.append((br, rec))
        return overdue

    def list_books(self) -> List[Book]:
        return self.books

    def list_borrowers(self) -> List[Borrower]:
        return self.borrowers
