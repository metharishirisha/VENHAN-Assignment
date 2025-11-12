# src/borrower.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import List
import uuid

@dataclass
class BorrowRecord:
    book_isbn: str
    borrowed_on: datetime
    due_date: datetime

    def is_overdue(self, when: datetime = None) -> bool:
        when = when or datetime.now()
        return when.date() > self.due_date.date()

    def days_overdue(self, when: datetime = None) -> int:
        when = when or datetime.now()
        delta = when.date() - self.due_date.date()
        return max(0, delta.days)

@dataclass
class Borrower:
    name: str
    contact: str
    membership_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    borrowed: List[BorrowRecord] = field(default_factory=list)

    def borrow(self, book_isbn: str, due_date: datetime) -> None:
        self.borrowed.append(BorrowRecord(book_isbn=book_isbn, borrowed_on=datetime.now(), due_date=due_date))

    def return_book(self, book_isbn: str) -> bool:
        for i, rec in enumerate(self.borrowed):
            if rec.book_isbn == book_isbn:
                self.borrowed.pop(i)
                return True
        return False
